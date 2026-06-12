from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ml.config import DATASET_PATH, PROJECT_ROOT


def main() -> None:
    output = PROJECT_ROOT / "data" / "samples" / "rideshare_sample.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with DATASET_PATH.open("r", encoding="utf-8") as source, output.open("w", encoding="utf-8") as target:
        for index, line in enumerate(source):
            if index > 1000:
                break
            target.write(line)
    print(output)


if __name__ == "__main__":
    main()
