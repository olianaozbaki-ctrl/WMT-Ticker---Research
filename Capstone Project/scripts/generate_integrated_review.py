"""Write the same integrated review JSON offered by the Streamlit application."""

import argparse
from pathlib import Path

from project2_engine.integrated import export_review, run_integrated_application


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    _, review = run_integrated_application(root)
    args.output.write_text(export_review(review), encoding="utf-8")


if __name__ == "__main__":
    main()
