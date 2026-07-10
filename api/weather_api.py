from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

import requests

from api.config import (
    DEFAULT_UNITS,
    OPENWEATHER_API_KEY,
    OPENWEATHER_CURRENT_URL,
    OPENWEATHER_FORECAST_URL,
    REQUEST_TIMEOUT_SECONDS,
)


class WeatherAPIError(Exception):
    """Raised when live weather data cannot be loaded."""


@dataclass
class WeatherSnapshot:
    city: str
    country: str
    temperature: float
    humidity: int
    wind_speed: float
    pressure: int
    visibility: int
    condition: str
    icon: str
    latitude: float
    longitude: float
    sunrise: str
    sunset: str
    date: str
    time: str


class OpenWeatherClient:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or OPENWEATHER_API_KEY

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key) and self.api_key != "YOUR_OPENWEATHERMAP_API_KEY"

    def _get(self, url: str, params: dict[str, Any]) -> dict[str, Any]:
        if not self.is_configured:
            raise WeatherAPIError("OpenWeatherMap API key is missing. Add OPENWEATHER_API_KEY and restart.")
        try:
            response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT_SECONDS)
        except requests.RequestException as exc:
            raise WeatherAPIError("No internet connection or weather service is unreachable.") from exc

        if response.status_code == 404:
            raise WeatherAPIError("City not found. Please check the city name.")
        if response.status_code == 401:
            raise WeatherAPIError("Invalid OpenWeatherMap API key.")
        if not response.ok:
            raise WeatherAPIError("Weather service failed. Please try again later.")
        return response.json()

    def get_current_weather(self, city: str) -> WeatherSnapshot:
        if not city.strip():
            raise WeatherAPIError("Please enter a city name.")
        data = self._get(
            OPENWEATHER_CURRENT_URL,
            {"q": city.strip(), "appid": self.api_key, "units": DEFAULT_UNITS},
        )
        timezone_offset = int(data.get("timezone", 0))
        now = datetime.utcnow().timestamp() + timezone_offset
        local_dt = datetime.utcfromtimestamp(now)
        sunrise = datetime.utcfromtimestamp(data["sys"]["sunrise"] + timezone_offset).strftime("%I:%M %p")
        sunset = datetime.utcfromtimestamp(data["sys"]["sunset"] + timezone_offset).strftime("%I:%M %p")
        weather = data.get("weather", [{}])[0]
        return WeatherSnapshot(
            city=data.get("name", city.title()),
            country=data.get("sys", {}).get("country", ""),
            temperature=float(data["main"]["temp"]),
            humidity=int(data["main"]["humidity"]),
            wind_speed=float(data["wind"]["speed"]),
            pressure=int(data["main"]["pressure"]),
            visibility=int(data.get("visibility", 0)),
            condition=str(weather.get("main", "Unknown")),
            icon=str(weather.get("icon", "01d")),
            latitude=float(data["coord"]["lat"]),
            longitude=float(data["coord"]["lon"]),
            sunrise=sunrise,
            sunset=sunset,
            date=local_dt.strftime("%A, %d %B %Y"),
            time=local_dt.strftime("%I:%M %p"),
        )

    def get_forecast(self, city: str) -> dict[str, list[dict[str, Any]]]:
        data = self._get(
            OPENWEATHER_FORECAST_URL,
            {"q": city.strip(), "appid": self.api_key, "units": DEFAULT_UNITS},
        )
        timezone_offset = int(data.get("city", {}).get("timezone", 0))
        hourly = []
        daily: dict[str, dict[str, Any]] = {}
        for item in data.get("list", []):
            dt = datetime.utcfromtimestamp(item["dt"] + timezone_offset)
            main = item["main"]
            weather = item.get("weather", [{}])[0]
            row = {
                "time": dt.strftime("%I %p"),
                "day": dt.strftime("%a"),
                "date": dt.strftime("%Y-%m-%d"),
                "temperature": float(main["temp"]),
                "humidity": int(main["humidity"]),
                "condition": weather.get("main", "Unknown"),
                "icon": weather.get("icon", "01d"),
                "wind_speed": float(item.get("wind", {}).get("speed", 0)),
                "rain": float(item.get("pop", 0)) * 100,
            }
            if len(hourly) < 8:
                hourly.append(row)
            key = row["date"]
            bucket = daily.setdefault(
                key,
                {
                    "day": dt.strftime("%A"),
                    "min_temperature": row["temperature"],
                    "max_temperature": row["temperature"],
                    "humidity_values": [],
                    "condition": row["condition"],
                },
            )
            bucket["min_temperature"] = min(bucket["min_temperature"], row["temperature"])
            bucket["max_temperature"] = max(bucket["max_temperature"], row["temperature"])
            bucket["humidity_values"].append(row["humidity"])
            if dt.hour in (9, 12, 15):
                bucket["condition"] = row["condition"]

        seven_day = []
        for bucket in list(daily.values())[:7]:
            humidity_values = bucket.pop("humidity_values")
            bucket["humidity"] = round(sum(humidity_values) / len(humidity_values))
            seven_day.append(bucket)
        return {"hourly": hourly, "daily": seven_day}
