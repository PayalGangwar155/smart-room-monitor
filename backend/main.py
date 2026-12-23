from datetime import date
import logging
import sqlite3

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import APIKeyHeader
from config import API_KEY
from database import get_connection, init_db
from models import Reading, Device

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Smart Room Monitor")
init_db()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

key_header = APIKeyHeader(name="X-API-Key")

def check_key(key: str = Depends(key_header)):
    if key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/readings", dependencies=[Depends(check_key)])
def add_reading(reading: Reading):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO readings (device_id, temperature, humidity) VALUES (?, ?, ?)",
            (reading.device_id, reading.temperature, reading.humidity),
        )
        conn.commit()
    except sqlite3.Error:
        logger.exception("Could not save reading")
        raise HTTPException(status_code=500, detail="Could not save reading")
    finally:
        conn.close()
    logger.info("Reading saved from %s", reading.device_id)
    return {"message": "saved"}

@app.get("/readings/latest")
def latest_reading():
    conn = get_connection()
    row = conn.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1").fetchone()
    conn.close()
    return dict(row) if row else {}

@app.get("/readings")
def history(
    start: date | None = None,
    end: date | None = None,
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
):
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM readings
           WHERE (? IS NULL OR date(created_at) >= ?)
             AND (? IS NULL OR date(created_at) <= ?)
           ORDER BY id DESC
           LIMIT ? OFFSET ?""",
        (str(start) if start else None, str(start) if start else None,
         str(end) if end else None, str(end) if end else None,
         limit, offset),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/devices", dependencies=[Depends(check_key)])
def register_device(device: Device):
    conn = get_connection()
    conn.execute("INSERT OR REPLACE INTO devices VALUES (?, ?)", (device.device_id, device.name))
    conn.commit()
    conn.close()
    return {"message": "registered"}

@app.get("/devices")
def list_devices():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM devices").fetchall()
    conn.close()
    return [dict(row) for row in rows]