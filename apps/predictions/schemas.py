from dataclasses import dataclass


@dataclass(frozen=True)
class PredictionInput:
    source: str
    destination: str
    cab_type: str
    name: str
    distance: float
    hour: int
    day: int
    month: int
    surge_multiplier: float = 1.0

