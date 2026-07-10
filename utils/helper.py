from __future__ import annotations

from datetime import datetime


def celsius(value: float) -> str:
    return f"{value:.1f}°C"


def percent(value: float) -> str:
    return f"{value:.0f}%"


def meters_to_km(value: int | float) -> str:
    return f"{float(value) / 1000:.1f} km"


def condition_emoji(condition: str) -> str:
    lookup = {
        "Clear": "☀",
        "Clouds": "☁",
        "Rain": "🌧",
        "Drizzle": "🌦",
        "Thunderstorm": "⛈",
        "Snow": "❄",
        "Mist": "🌫",
        "Haze": "🌫",
        "Fog": "🌫",
    }
    return lookup.get(condition, "☁")


def current_date_time() -> tuple[str, str]:
    now = datetime.now()
    return now.strftime("%A, %d %B %Y"), now.strftime("%I:%M %p")
