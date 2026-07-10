from __future__ import annotations

from pathlib import Path

try:
    from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import accuracy_score, mean_absolute_error, r2_score
    from sklearn.tree import DecisionTreeRegressor
except ModuleNotFoundError:
    RandomForestClassifier = RandomForestRegressor = LinearRegression = DecisionTreeRegressor = None

ROOT = Path(__file__).resolve().parents[1]

import sys

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.preprocess import prepare_classification_data, prepare_regression_data
from utils.serializer import dump_model
from utils.simple_ml import RuleBasedRegressor, SimpleConditionClassifier


MODEL_DIR = ROOT / "models"


def train_regressor(target: str, output_name: str, algorithm: str):
    x_train, x_test, y_train, y_test = prepare_regression_data(target)
    if RandomForestRegressor is None:
        model = RuleBasedRegressor(target)
    elif algorithm == "linear":
        model = LinearRegression()
    elif algorithm == "decision_tree":
        model = DecisionTreeRegressor(max_depth=8, random_state=42)
    else:
        model = RandomForestRegressor(n_estimators=180, max_depth=12, random_state=42)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    if RandomForestRegressor is None:
        errors = [abs(float(actual) - float(predicted)) for actual, predicted in zip(y_test, predictions)]
        metrics = {"mae": round(sum(errors) / max(1, len(errors)), 3), "r2": 0.0}
    else:
        metrics = {
            "mae": round(mean_absolute_error(y_test, predictions), 3),
            "r2": round(r2_score(y_test, predictions), 3),
        }
    dump_model(model, MODEL_DIR / output_name)
    return metrics


def train_condition_classifier():
    x_train, x_test, y_train, y_test, encoder = prepare_classification_data()
    model = SimpleConditionClassifier() if RandomForestClassifier is None else RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    dump_model(model, MODEL_DIR / "condition_model.pkl")
    dump_model(encoder, MODEL_DIR / "condition_encoder.pkl")
    if RandomForestClassifier is None:
        matches = sum(int(a == b) for a, b in zip(y_test, predictions))
        return {"accuracy": round(matches / max(1, len(y_test)), 3)}
    return {"accuracy": round(accuracy_score(y_test, predictions), 3)}


def train_all_models() -> dict[str, dict[str, float]]:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    return {
        "temperature": train_regressor("temperature", "temperature_model.pkl", "random_forest"),
        "humidity": train_regressor("humidity", "humidity_model.pkl", "linear"),
        "wind_speed": train_regressor("wind_speed", "wind_model.pkl", "decision_tree"),
        "rain_probability": train_regressor("rain_probability", "rain_model.pkl", "random_forest"),
        "weather_condition": train_condition_classifier(),
    }


if __name__ == "__main__":
    scores = train_all_models()
    for name, metrics in scores.items():
        print(f"{name}: {metrics}")
