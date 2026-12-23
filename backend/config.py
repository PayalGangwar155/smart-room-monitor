import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_PATH = os.getenv("DATABASE_PATH", "readings.db")
API_KEY = os.getenv("API_KEY", "dev-key")