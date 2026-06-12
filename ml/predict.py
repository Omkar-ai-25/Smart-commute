import pandas as pd

from ml.config import PRICE_MODEL_PATH, TRAFFIC_MODEL_PATH
from ml.preprocessing import clean_rideshare_data
from ml.registry import load_model

_price_model = None
_traffic_model = None


class ModelArtifactNotFound(FileNotFoundError):
    pass


def _prepare_payload(payload: dict) -> pd.DataFrame:
    return clean_rideshare_data(pd.DataFrame([payload]))


def _load_price_model():
    global _price_model
    if _price_model is None:
        if not PRICE_MODEL_PATH.exists():
            raise ModelArtifactNotFound(f"Price model not found: {PRICE_MODEL_PATH}")
        _price_model = load_model(PRICE_MODEL_PATH)
    return _price_model


def _load_traffic_model():
    global _traffic_model
    if _traffic_model is None:
        if not TRAFFIC_MODEL_PATH.exists():
            raise ModelArtifactNotFound(f"Traffic model not found: {TRAFFIC_MODEL_PATH}")
        _traffic_model = load_model(TRAFFIC_MODEL_PATH)
    return _traffic_model


def predict_price(payload: dict):
    model = _load_price_model()
    frame = _prepare_payload(payload)
    return float(model.predict(frame)[0])


def predict_surge(payload: dict):
    model = _load_traffic_model()
    frame = _prepare_payload(payload)
    if hasattr(model, "predict_proba"):
        return float(model.predict_proba(frame)[0][1])
    return float(model.predict(frame)[0])
