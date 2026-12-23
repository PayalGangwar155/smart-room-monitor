import random
import time

import requests

API_URL = "http://127.0.0.1:8000/readings"
API_KEY = "dev-key"

temperature = 25.0
humidity = 50.0

while True:
    temperature = round(min(40, max(15, temperature + random.uniform(-0.5, 0.5))), 1)
    humidity = round(min(80, max(30, humidity + random.uniform(-1, 1))), 1)
    reading = {"device_id": "room-1", "temperature": temperature, "humidity": humidity}
    for attempt in range(1, 4):
        try:
            response = requests.post(API_URL, json=reading, headers={"X-API-Key": API_KEY}, timeout=5)
            response.raise_for_status()
            print(response.status_code, reading)
            break
        except requests.RequestException:
            print(f"Send failed, attempt {attempt} of 3")
            time.sleep(2)
    time.sleep(5)