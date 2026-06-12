import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ml.training import train_all


def main() -> None:
    train_all()


if __name__ == "__main__":
    main()
