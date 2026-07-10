from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from api.config import MODEL_DIR
from utils.preprocess import FEATURE_COLUMNS
from utils.serializer import load_model


class ModelMissingError(Exception):
    """Raised when a required model file is unavailable."""


class WeatherPredictor:
    def __init__(self, model_dir: Path = MODEL_DIR) -> None:
        self.model_dir = model_dir
        self.models: dict[str, Any] = {}
        self.condition_encoder = None
        self.load_models()

    def _load(self, file_name: str):
        path = self.model_dir / file_name
        if not path.exists():
            raise ModelMissingError(f"Model missing: {path.name}. Run models/train_model.py first.")
        return load_model(path)

    def load_models(self) -> None:
        self.models = {
            "temperature": self._load("temperature_model.pkl"),
            "humidity": self._load("humidity_model.pkl"),
            "wind_speed": self._load("wind_model.pkl"),
            "rain_probability": self._load("rain_model.pkl"),
            "weather_condition": self._load("condition_model.pkl"),
        }
        encoder_path = self.model_dir / "condition_encoder.pkl"
        if encoder_path.exists():
            self.condition_encoder = load_model(encoder_path)

    def predict(self, features: pd.DataFrame) -> dict[str, Any]:
        aligned = features.reindex(columns=FEATURE_COLUMNS, fill_value=0)
        result = {
            "temperature": float(self.models["temperature"].predict(aligned.drop(columns=["temperature"], errors="ignore"))[0]),
            "humidity": float(self.models["humidity"].predict(aligned.drop(columns=["humidity"], errors="ignore"))[0]),
            "wind_speed": float(self.models["wind_speed"].predict(aligned.drop(columns=["wind_speed"], errors="ignore"))[0]),
            "rain_probability": float(self.models["rain_probability"].predict(aligned)[0]),
        }
        encoded_condition = int(self.models["weather_condition"].predict(aligned)[0])
        if self.condition_encoder is not None:
            result["weather_condition"] = self.condition_encoder.inverse_transform([encoded_condition])[0]
        else:
            result["weather_condition"] = str(encoded_condition)
        result["rain_probability"] = max(0.0, min(100.0, result["rain_probability"]))
        return result
