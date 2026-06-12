from ml.config import DATASET_PATH
from ml.features import PRICE_FEATURES, SURGE_FEATURES


def test_dataset_path_contract():
    assert DATASET_PATH.name == "rideshare_kaggle.csv"


def test_feature_contracts_are_non_empty():
    assert PRICE_FEATURES
    assert SURGE_FEATURES
    assert "surge_multiplier" not in SURGE_FEATURES

