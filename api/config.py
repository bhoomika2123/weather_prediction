import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = BASE_DIR / "data" / "weather_dataset.csv"
MODEL_DIR = BASE_DIR / "models"
ASSET_DIR = BASE_DIR / "assets"

OPENWEATHER_API_KEY = "9cbb977411b96de6eaeaf23963258672"
OPENWEATHER_CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
OPENWEATHER_FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
REQUEST_TIMEOUT_SECONDS = 12

DEFAULT_CITY = "Mangaluru"
DEFAULT_UNITS = "metric"
