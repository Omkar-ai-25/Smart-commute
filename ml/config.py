from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "rideshare_kaggle.csv"
ARTIFACT_DIR = PROJECT_ROOT / "ml" / "artifacts"
PRICE_MODEL_PATH = ARTIFACT_DIR / "price_model.pkl"
TRAFFIC_MODEL_PATH = ARTIFACT_DIR / "traffic_model.pkl"
METRICS_CSV_PATH = ARTIFACT_DIR / "metrics_report.csv"
METRICS_JSON_PATH = ARTIFACT_DIR / "metrics_report.json"
PRICE_FEATURE_IMPORTANCE_CSV_PATH = ARTIFACT_DIR / "price_feature_importance.csv"
PRICE_FEATURE_IMPORTANCE_JSON_PATH = ARTIFACT_DIR / "price_feature_importance.json"
TRAFFIC_FEATURE_IMPORTANCE_CSV_PATH = ARTIFACT_DIR / "traffic_feature_importance.csv"
TRAFFIC_FEATURE_IMPORTANCE_JSON_PATH = ARTIFACT_DIR / "traffic_feature_importance.json"
RANDOM_STATE = 42
VALIDATION_SIZE = 0.2
TRAINING_SAMPLE_SIZE = 120000
