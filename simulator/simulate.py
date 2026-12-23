import random
import time

temperature = 25.0
humidity = 50.0

while True:
    temperature = round(min(40, max(15, temperature + random.uniform(-0.5, 0.5))), 1)
    humidity = round(min(80, max(30, humidity + random.uniform(-1, 1))), 1)
    print(f"room-1 | temperature: {temperature} | humidity: {humidity}")
    time.sleep(5)