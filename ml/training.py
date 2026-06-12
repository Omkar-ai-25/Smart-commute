import json
import math
import time
import warnings
from dataclasses import asdict, dataclass

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, GradientBoostingRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, mean_squared_error, precision_score, r2_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from ml.config import (
    ARTIFACT_DIR,
    DATASET_PATH,
    METRICS_CSV_PATH,
    METRICS_JSON_PATH,
    PRICE_FEATURE_IMPORTANCE_CSV_PATH,
    PRICE_FEATURE_IMPORTANCE_JSON_PATH,
    PRICE_MODEL_PATH,
    RANDOM_STATE,
    TRAFFIC_FEATURE_IMPORTANCE_CSV_PATH,
    TRAFFIC_FEATURE_IMPORTANCE_JSON_PATH,
    TRAFFIC_MODEL_PATH,
    TRAINING_SAMPLE_SIZE,
    VALIDATION_SIZE,
)
from ml.features import CATEGORICAL_FEATURES, NUMERIC_FEATURES, PRICE_FEATURES, PRICE_TARGET, SURGE_FEATURES, SURGE_TARGET
from ml.preprocessing import clean_rideshare_data, priced_rows
from ml.registry import save_model

warnings.filterwarnings("ignore", category=UserWarning)


@dataclass
class ModelResult:
    task: str
    model_name: str
    metric_name: str
    metric_value: float
    secondary_metrics: dict
    fit_seconds: float
    status: str = "ok"


def load_dataset(path=DATASET_PATH) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def limit_training_rows(df: pd.DataFrame, max_rows: int = TRAINING_SAMPLE_SIZE) -> pd.DataFrame:
    if max_rows and len(df) > max_rows:
        return df.sample(n=max_rows, random_state=RANDOM_STATE).reset_index(drop=True)
    return df.reset_index(drop=True)


def build_preprocessor(features: list[str]) -> ColumnTransformer:
    categorical = [column for column in CATEGORICAL_FEATURES if column in features]
    numeric = [column for column in NUMERIC_FEATURES if column in features]

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric),
            ("categorical", categorical_pipeline, categorical),
        ],
        remainder="drop",
    )


def optional_regressors() -> dict:
    models = {}
    try:
        from xgboost import XGBRegressor

        models["XGBoost Regressor"] = XGBRegressor(
            n_estimators=120,
            learning_rate=0.08,
            max_depth=6,
            subsample=0.9,
            colsample_bytree=0.9,
            objective="reg:squarederror",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )
    except Exception:
        pass

    try:
        from catboost import CatBoostRegressor

        models["CatBoost Regressor"] = CatBoostRegressor(
            iterations=160,
            depth=8,
            learning_rate=0.08,
            loss_function="RMSE",
            random_seed=RANDOM_STATE,
            verbose=False,
        )
    except Exception:
        pass

    return models


def optional_classifiers() -> dict:
    models = {}
    try:
        from xgboost import XGBClassifier

        models["XGBoost Classifier"] = XGBClassifier(
            n_estimators=120,
            learning_rate=0.08,
            max_depth=6,
            subsample=0.9,
            colsample_bytree=0.9,
            eval_metric="logloss",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )
    except Exception:
        pass

    try:
        from catboost import CatBoostClassifier

        models["CatBoost Classifier"] = CatBoostClassifier(
            iterations=160,
            depth=8,
            learning_rate=0.08,
            loss_function="Logloss",
            random_seed=RANDOM_STATE,
            verbose=False,
        )
    except Exception:
        pass

    return models


def regression_candidates() -> dict:
    models = {
        "Linear Regression": LinearRegression(),
        "Ridge Regression": Ridge(alpha=1.0, random_state=RANDOM_STATE),
        "Decision Tree Regressor": DecisionTreeRegressor(max_depth=14, min_samples_leaf=30, random_state=RANDOM_STATE),
        "Random Forest Regressor": RandomForestRegressor(n_estimators=40, max_depth=16, min_samples_leaf=12, random_state=RANDOM_STATE, n_jobs=-1),
        "Gradient Boosting Regressor": GradientBoostingRegressor(n_estimators=80, random_state=RANDOM_STATE),
    }
    models.update(optional_regressors())
    return models


def classification_candidates() -> dict:
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE),
        "Decision Tree Classifier": DecisionTreeClassifier(max_depth=10, min_samples_leaf=30, class_weight="balanced", random_state=RANDOM_STATE),
        "Random Forest Classifier": RandomForestClassifier(n_estimators=40, max_depth=14, min_samples_leaf=12, class_weight="balanced", random_state=RANDOM_STATE, n_jobs=-1),
        "Gradient Boosting Classifier": GradientBoostingClassifier(n_estimators=80, random_state=RANDOM_STATE),
    }
    models.update(optional_classifiers())
    return models


def make_pipeline(model, features: list[str]) -> Pipeline:
    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor(features)),
            ("model", model),
        ]
    )


def evaluate_regression_models(df: pd.DataFrame):
    model_df = priced_rows(df)
    x = model_df[PRICE_FEATURES]
    y = model_df[PRICE_TARGET]
    x_train, x_valid, y_train, y_valid = train_test_split(x, y, test_size=VALIDATION_SIZE, random_state=RANDOM_STATE)

    results = []
    best_model = None
    best_score = float("inf")

    for name, estimator in regression_candidates().items():
        start = time.perf_counter()
        pipeline = make_pipeline(estimator, PRICE_FEATURES)
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_valid)
        rmse = math.sqrt(mean_squared_error(y_valid, predictions))
        metrics = {
            "mae": mean_absolute_error(y_valid, predictions),
            "rmse": rmse,
            "r2": r2_score(y_valid, predictions),
        }
        results.append(ModelResult("price_regression", name, "rmse", rmse, metrics, time.perf_counter() - start))
        if rmse < best_score:
            best_score = rmse
            best_model = pipeline

    return best_model, results


def evaluate_classification_models(df: pd.DataFrame):
    model_df = priced_rows(df)
    x = model_df[SURGE_FEATURES]
    y = model_df[SURGE_TARGET]
    x_train, x_valid, y_train, y_valid = train_test_split(
        x,
        y,
        test_size=VALIDATION_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    results = []
    best_model = None
    best_score = -1.0

    for name, estimator in classification_candidates().items():
        start = time.perf_counter()
        pipeline = make_pipeline(estimator, SURGE_FEATURES)
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_valid)
        if hasattr(pipeline, "predict_proba"):
            probabilities = pipeline.predict_proba(x_valid)[:, 1]
            roc_auc = roc_auc_score(y_valid, probabilities)
        else:
            roc_auc = roc_auc_score(y_valid, predictions)
        metrics = {
            "accuracy": accuracy_score(y_valid, predictions),
            "precision": precision_score(y_valid, predictions, zero_division=0),
            "recall": recall_score(y_valid, predictions, zero_division=0),
            "f1": f1_score(y_valid, predictions, zero_division=0),
            "roc_auc": roc_auc,
        }
        results.append(ModelResult("surge_classification", name, "f1", metrics["f1"], metrics, time.perf_counter() - start))
        if metrics["f1"] > best_score:
            best_score = metrics["f1"]
            best_model = pipeline

    return best_model, results


def write_metrics_report(results: list[ModelResult]) -> None:
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    best_by_task = {}
    for result in results:
        current_best = best_by_task.get(result.task)
        if current_best is None:
            best_by_task[result.task] = result
        elif result.metric_name == "rmse" and result.metric_value < current_best.metric_value:
            best_by_task[result.task] = result
        elif result.metric_name != "rmse" and result.metric_value > current_best.metric_value:
            best_by_task[result.task] = result

    for result in results:
        row = asdict(result)
        row.update(result.secondary_metrics)
        row.pop("secondary_metrics")
        row["is_best"] = result is best_by_task[result.task]
        rows.append(row)

    report = pd.DataFrame(rows)
    report.to_csv(METRICS_CSV_PATH, index=False)
    METRICS_JSON_PATH.write_text(json.dumps(rows, indent=2), encoding="utf-8")


def extract_feature_importance(model: Pipeline) -> pd.DataFrame:
    preprocessor = model.named_steps["preprocessor"]
    estimator = model.named_steps["model"]
    feature_names = preprocessor.get_feature_names_out()

    if hasattr(estimator, "feature_importances_"):
        importance = estimator.feature_importances_
    elif hasattr(estimator, "coef_"):
        coef = estimator.coef_
        if getattr(coef, "ndim", 1) > 1:
            importance = abs(coef).mean(axis=0)
        else:
            importance = abs(coef)
    else:
        importance = [0.0] * len(feature_names)

    report = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": importance,
        }
    )
    return report.sort_values("importance", ascending=False).reset_index(drop=True)


def write_feature_importance(model: Pipeline, csv_path, json_path) -> None:
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    report = extract_feature_importance(model)
    report.to_csv(csv_path, index=False)
    json_path.write_text(report.to_json(orient="records", indent=2), encoding="utf-8")


def train_all() -> list[ModelResult]:
    raw = load_dataset()
    cleaned = limit_training_rows(clean_rideshare_data(raw))
    price_model, regression_results = evaluate_regression_models(cleaned)
    traffic_model, classification_results = evaluate_classification_models(cleaned)
    save_model(price_model, PRICE_MODEL_PATH)
    save_model(traffic_model, TRAFFIC_MODEL_PATH)
    write_feature_importance(price_model, PRICE_FEATURE_IMPORTANCE_CSV_PATH, PRICE_FEATURE_IMPORTANCE_JSON_PATH)
    write_feature_importance(traffic_model, TRAFFIC_FEATURE_IMPORTANCE_CSV_PATH, TRAFFIC_FEATURE_IMPORTANCE_JSON_PATH)
    results = regression_results + classification_results
    write_metrics_report(results)
    return results


if __name__ == "__main__":
    completed = train_all()
    for item in completed:
        print(f"{item.task} | {item.model_name} | {item.metric_name}={item.metric_value:.4f}")
