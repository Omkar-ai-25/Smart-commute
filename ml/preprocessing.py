import pandas as pd

from ml.features import CATEGORICAL_FEATURES, NUMERIC_FEATURES


DEFAULT_FEATURE_VALUES = {
    "day": 1,
    "month": 12,
    "name": "Lyft",
    "surge_multiplier": 1.0,
    "apparentTemperature": None,
    "precipIntensity": 0.0,
    "precipProbability": 0.0,
    "humidity": 0.7,
    "windSpeed": 5.0,
    "windGust": 5.0,
    "visibility": 10.0,
    "cloudCover": 0.5,
    "uvIndex": 0.0,
    "moonPhase": 0.5,
    "short_summary": "Unknown",
    "icon": "Unknown",
}


def clean_rideshare_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    for column, value in DEFAULT_FEATURE_VALUES.items():
        if column not in cleaned:
            cleaned[column] = value

    if "temperature" in cleaned and "apparentTemperature" in cleaned:
        cleaned["apparentTemperature"] = cleaned["apparentTemperature"].fillna(cleaned["temperature"])

    for column in cleaned.select_dtypes(include="object").columns:
        cleaned[column] = cleaned[column].astype(str).str.strip()

    cleaned = cleaned.drop(columns=["id", "visibility.1"], errors="ignore")
    if "datetime" in cleaned:
        cleaned["datetime"] = pd.to_datetime(cleaned["datetime"], errors="coerce")
        cleaned["hour"] = cleaned["hour"].fillna(cleaned["datetime"].dt.hour)
        cleaned["day"] = cleaned["day"].fillna(cleaned["datetime"].dt.day)
        cleaned["month"] = cleaned["month"].fillna(cleaned["datetime"].dt.month)
    cleaned["route"] = cleaned["source"].astype(str) + " -> " + cleaned["destination"].astype(str)
    cleaned["is_premium"] = cleaned["name"].str.contains("Lux|Black|SUV|XL", case=False, na=False).astype(int)
    cleaned["is_shared"] = cleaned["name"].str.contains("Shared|Pool", case=False, na=False).astype(int)
    cleaned["is_surge"] = (cleaned["surge_multiplier"] > 1).astype(int)

    for column in CATEGORICAL_FEATURES:
        if column in cleaned:
            cleaned[column] = cleaned[column].fillna("Unknown")

    for column in NUMERIC_FEATURES:
        if column in cleaned:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    return cleaned


def priced_rows(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["price"].notna()].copy()
