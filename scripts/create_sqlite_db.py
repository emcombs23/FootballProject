#!/usr/bin/env python3
"""Create an SQLite database from CSV files using pandas.

Usage:
  python3 scripts/create_sqlite_db.py --db football.db

By default the script looks for the CSV files in the current working directory:
  - defensiveData.csv
  - downsData.csv
  - offensiveData.csv
  - winsData.csv

You can override the CSV directory with `--csv-dir` and the DB path with `--db`.
"""
from pathlib import Path
import argparse
import sys
import pandas as pd
from sqlalchemy import create_engine


def build_db(db_path: Path, csv_dir: Path, files):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{db_path}")

    for filename in files:
        csv_path = csv_dir / filename
        if not csv_path.exists():
            print(f"Warning: {csv_path} not found — skipping", file=sys.stderr)
            continue

        print(f"Reading {csv_path}...")
        try:
            df = pd.read_csv(csv_path)
        except Exception as e:
            print(f"Error reading {csv_path}: {e}", file=sys.stderr)
            continue

        table_name = csv_path.stem
        print(f"Writing {len(df)} rows to table '{table_name}' in {db_path}...")
        try:
            df.to_sql(table_name, engine, index=False, if_exists='replace')
        except Exception as e:
            print(f"Error writing table {table_name}: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="Create SQLite DB from CSV files using pandas")
    parser.add_argument("--db", default="football.db", help="Path for the output sqlite database")
    parser.add_argument("--csv-dir", default=".", help="Directory containing the CSV files")
    parser.add_argument("--files", nargs="*",
                        default=["defensiveData.csv", "downsData.csv", "offensiveData.csv", "winsData.csv"],
                        help="List of CSV filenames to import (default: four project CSVs)")
    args = parser.parse_args()

    csv_dir = Path(args.csv_dir).resolve()
    db_path = Path(args.db).resolve()

    print(f"CSV directory: {csv_dir}")
    print(f"Output DB: {db_path}")

    build_db(db_path, csv_dir, args.files)

    print("All done.")


if __name__ == "__main__":
    main()
