from datetime import date
from fastapi import FastAPI, HTTPException
from database import get_connection, init_db
from models import Reading
import sqlite3
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Smart Room Monitor")
init_db()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/readings")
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
def history(start: date | None = None, end: date | None = None):
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM readings
           WHERE (? IS NULL OR date(created_at) >= ?)
             AND (? IS NULL OR date(created_at) <= ?)
           ORDER BY id DESC""",
        (str(start) if start else None, str(start) if start else None,
         str(end) if end else None, str(end) if end else None),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]