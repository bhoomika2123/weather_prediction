from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder
except ModuleNotFoundError:
    def train_test_split(x, y, test_size=0.2, random_state=42, stratify=None):
        split_at = max(1, int(len(x) * (1 - test_size)))
        return x.iloc[:split_at], x.iloc[split_at:], y[:split_at], y[split_at:]

    class LabelEncoder:
        def fit_transform(self, values):
            self.classes_ = sorted(set(values))
            lookup = {value: index for index, value in enumerate(self.classes_)}
            return [lookup[value] for value in values]

        def inverse_transform(self, values):
            return [self.classes_[int(value)] for value in values]

from api.config import DATASET_PATH

FEATURE_COLUMNS = ["humidity", "wind_speed", "pressure", "visibility", "cloud_cover", "month", "day"]
TARGET_COLUMNS = ["temperature", "humidity", "wind_speed", "rain_probability", "weather_condition"]


def load_weather_dataset(path: Path = DATASET_PATH) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Dataset missing: {path}")
    df = pd.read_csv(path)
    required = set(FEATURE_COLUMNS + TARGET_COLUMNS)
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset missing columns: {', '.join(sorted(missing))}")
    return df


def prepare_regression_data(target: str, path: Path = DATASET_PATH):
    df = load_weather_dataset(path)
    x = df[FEATURE_COLUMNS].copy()
    if target in x.columns:
        x = x.drop(columns=[target])
    y = df[target].copy()
    return train_test_split(x, y, test_size=0.2, random_state=42)


def prepare_classification_data(path: Path = DATASET_PATH):
    df = load_weather_dataset(path)
    encoder = LabelEncoder()
    x = df[FEATURE_COLUMNS].copy()
    y = encoder.fit_transform(df["weather_condition"])
    split = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)
    return (*split, encoder)


def live_snapshot_to_features(snapshot) -> pd.DataFrame:
    now = pd.Timestamp.now()
    return pd.DataFrame(
        [
            {
                "humidity": snapshot.humidity,
                "wind_speed": snapshot.wind_speed,
                "pressure": snapshot.pressure,
                "visibility": snapshot.visibility,
                "cloud_cover": 50,
                "month": now.month,
                "day": now.day,
            }
        ]
    )
