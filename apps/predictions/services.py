import logging

from apps.predictions.models import PredictionHistory
from ml.predict import predict_price, predict_surge


logger = logging.getLogger(__name__)
SURGE_THRESHOLD = 0.5


def normalize_prediction_payload(payload: dict) -> dict:
    cab_type = payload["cab_type"]
    default_name = "Lyft" if cab_type == "Lyft" else "UberX"
    return {
        **payload,
        "name": payload.get("name", default_name),
        "day": payload.get("day", 1),
        "month": payload.get("month", 12),
        "surge_multiplier": payload.get("surge_multiplier", 1.0),
        "apparentTemperature": payload.get("apparentTemperature", payload["temperature"]),
        "precipIntensity": payload.get("precipIntensity", 0.0),
        "precipProbability": payload.get("precipProbability", 0.0),
        "humidity": payload.get("humidity", 0.7),
        "windSpeed": payload.get("windSpeed", 5.0),
        "windGust": payload.get("windGust", 5.0),
        "visibility": payload.get("visibility", 10.0),
        "cloudCover": payload.get("cloudCover", 0.5),
        "uvIndex": payload.get("uvIndex", 0.0),
        "moonPhase": payload.get("moonPhase", 0.5),
        "short_summary": payload.get("short_summary", "Unknown"),
        "icon": payload.get("icon", "Unknown"),
    }


def create_prediction(payload: dict) -> dict:
    history = PredictionHistory.objects.create(
        source=payload["source"],
        destination=payload["destination"],
        cab_type=payload["cab_type"],
        distance=payload["distance"],
        hour=payload["hour"],
        temperature=payload["temperature"],
        request_payload=payload,
    )

    try:
        model_payload = normalize_prediction_payload(payload)
        estimated_price = round(predict_price(model_payload), 2)
        surge_probability = predict_surge(model_payload)
        traffic_status = "Surge" if surge_probability >= SURGE_THRESHOLD else "Normal"
        response = {
            "estimated_price": estimated_price,
            "traffic_status": traffic_status,
        }
        history.estimated_price = estimated_price
        history.traffic_status = traffic_status
        history.response_payload = response
        history.save(update_fields=["estimated_price", "traffic_status", "response_payload"])
        logger.info("Prediction completed", extra={"prediction_history_id": history.id})
        return response
    except Exception as exc:
        history.error_message = str(exc)
        history.save(update_fields=["error_message"])
        logger.exception("Prediction failed", extra={"prediction_history_id": history.id})
        raise
