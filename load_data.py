"""Load a football data file with pandas and print a quick summary.

Usage:
    python load_data.py                  # loads data/games.csv
    python load_data.py data/other.csv   # loads a specific file
"""

import argparse
import sys
from pathlib import Path

import pandas as pd

DEFAULT_PATH = Path(__file__).parent / "data" / "games.csv"

READERS = {
    ".csv": pd.read_csv,
    ".json": pd.read_json,
    ".parquet": pd.read_parquet,
    ".xlsx": pd.read_excel,
}


def load_data(path: str | Path) -> pd.DataFrame:
    """Read a CSV, JSON, Parquet or Excel file into a DataFrame."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"No file at {path}")

    reader = READERS.get(path.suffix.lower())
    if reader is None:
        supported = ", ".join(READERS)
        raise ValueError(f"Unsupported file type '{path.suffix}'. Use one of: {supported}")

    return reader(path)


def summarize(df: pd.DataFrame) -> None:
    """Print the shape, column types, first rows and missing values."""
    print(f"Rows: {len(df):,}  Columns: {len(df.columns)}\n")
    print("Column types:")
    print(df.dtypes.to_string(), "\n")
    print("First rows:")
    print(df.head().to_string(), "\n")

    missing = df.isna().sum()
    missing = missing[missing > 0]
    if missing.empty:
        print("No missing values.")
    else:
        print("Missing values:")
        print(missing.to_string())


def main() -> None:
    parser = argparse.ArgumentParser(description="Load a data file and summarize it.")
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_PATH,
        help="Path to a .csv, .json, .parquet or .xlsx file (default: data/games.csv)",
    )
    args = parser.parse_args()

    try:
        df = load_data(args.path)
    except (FileNotFoundError, ValueError) as error:
        sys.exit(f"Error: {error}")

    summarize(df)


if __name__ == "__main__":
    main()
