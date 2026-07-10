from __future__ import annotations

import pickle
from pathlib import Path
from typing import Any

try:
    import joblib
except ModuleNotFoundError:
    joblib = None


def dump_model(model: Any, path: Path) -> None:
    if joblib is not None:
        joblib.dump(model, path)
        return
    with path.open("wb") as file:
        pickle.dump(model, file)


def load_model(path: Path) -> Any:
    if joblib is not None:
        return joblib.load(path)
    with path.open("rb") as file:
        return pickle.load(file)
