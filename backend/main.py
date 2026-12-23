from fastapi import FastAPI
from database import get_connection, init_db
from models import Reading

app = FastAPI(title="Smart Room Monitor")
init_db()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/readings")
def add_reading(reading: Reading):
    conn = get_connection()
    conn.execute(
        "INSERT INTO readings (device_id, temperature, humidity) VALUES (?, ?, ?)",
        (reading.device_id, reading.temperature, reading.humidity),
    )
    conn.commit()
    conn.close()
    return {"message": "saved"}