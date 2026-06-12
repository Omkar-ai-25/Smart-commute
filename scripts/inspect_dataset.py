import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ml.training import load_dataset


def main() -> None:
    df = load_dataset()
    print(df.info())
    print(df.head())


if __name__ == "__main__":
    main()
