PRICE_TARGET = "price"
SURGE_TARGET = "is_surge"

BASE_FEATURES = [
    "hour",
    "day",
    "month",
    "source",
    "destination",
    "cab_type",
    "name",
    "distance",
    "surge_multiplier",
    "temperature",
    "apparentTemperature",
    "precipIntensity",
    "precipProbability",
    "humidity",
    "windSpeed",
    "windGust",
    "visibility",
    "cloudCover",
    "uvIndex",
    "moonPhase",
    "short_summary",
    "icon",
    "route",
    "is_premium",
    "is_shared",
]

PRICE_FEATURES = BASE_FEATURES
SURGE_FEATURES = [feature for feature in BASE_FEATURES if feature != "surge_multiplier"]

CATEGORICAL_FEATURES = [
    "source",
    "destination",
    "cab_type",
    "name",
    "short_summary",
    "icon",
    "route",
]

NUMERIC_FEATURES = [feature for feature in BASE_FEATURES if feature not in CATEGORICAL_FEATURES]

