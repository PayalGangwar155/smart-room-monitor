# Smart Room Monitor

Monitors room temperature and humidity using an ESP32 or a simulator, with a FastAPI backend and React dashboard.
## Planned Features

- Live temperature and humidity readings
- History charts
- Threshold alerts
- CSV export
## API

- `POST /readings`: save a reading (needs `X-API-Key`)
- `GET /readings`: history with date filters and pagination
- `GET /readings/latest`: latest reading
- `POST /devices`: register a device (needs `X-API-Key`)
- `GET /devices`: list devices

## Run the Backend

    cd backend
    pip install -r requirements.txt
    python -m uvicorn main:app --reload

API docs: http://127.0.0.1:8000/docs
Author:
Payal gangwar
