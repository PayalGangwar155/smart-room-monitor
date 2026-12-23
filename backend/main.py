from fastapi import FastAPI, HTTPException
from database import get_connection, init_db
from models import Reading
import sqlite3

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
        raise HTTPException(status_code=500, detail="Could not save reading")
    finally:
        conn.close()
    return {"message": "saved"}

@app.get("/readings/latest")
def latest_reading():
    conn = get_connection()
    row = conn.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1").fetchone()
    conn.close()
    return dict(row) if row else {}

@app.get("/readings")
def history():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM readings ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]