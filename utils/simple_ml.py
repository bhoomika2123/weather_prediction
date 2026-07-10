from __future__ import annotations

from collections import Counter

class MeanRegressor:
    def __init__(self):
        self.value = 0.0

    def fit(self, _x, y):
        values = list(y)
        self.value = float(sum(values) / max(1, len(values)))
        return self

    def predict(self, x):
        return [self.value for _ in range(len(x))]

class RuleBasedRegressor:
    def __init__(self, target: str):
        self.target = target
        self.value = 0.0

    def fit(self, _x, y):
        values = list(y)
        self.value = float(sum(values) / max(1, len(values)))
        return self

    def predict(self, x):
        rows = x.to_dict("records") if hasattr(x, "to_dict") else x
        predictions = []
        for row in rows:
            humidity = float(row.get("humidity", 65))
            wind = float(row.get("wind_speed", 4))
            pressure = float(row.get("pressure", 1012))
            visibility = float(row.get("visibility", 7000))
            cloud = float(row.get("cloud_cover", 50))
            month = float(row.get("month", 6))
            if self.target == "temperature":
                value = 31 - humidity * 0.045 + (month - 6) * 0.25 + (pressure - 1012) * 0.02
            elif self.target == "humidity":
                value = humidity
            elif self.target == "wind_speed":
                value = wind
            else:
                value = cloud * 0.55 + humidity * 0.28 - pressure * 0.02 + (10000 - visibility) * 0.003
            predictions.append(max(0.0, float(value)))
        return predictions

class SimpleConditionClassifier:
    def __init__(self):
        self.default = 0

    def fit(self, _x, y):
        self.default = Counter(y).most_common(1)[0][0] if len(y) else 0
        return self

    def predict(self, x):
        rows = x.to_dict("records") if hasattr(x, "to_dict") else x
        predictions = []
        for row in rows:
            humidity = float(row.get("humidity", 65))
            cloud = float(row.get("cloud_cover", 50))
            visibility = float(row.get("visibility", 7000))
            if visibility < 2500:
                predictions.append(2)
            elif humidity > 75 and cloud > 65:
                predictions.append(3)
            elif cloud > 55:
                predictions.append(1)
            else:
                predictions.append(0)
        return predictions
