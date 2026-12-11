"""Penguins ETL pipeline.

Reads penguin measurements from a CSV, cleans them (removes NA values in body mass, duplicate rows, converts body mass from g to kg), and saves the result as a new CSV.
"""

from pathlib import Path

import pandas as pd

INPUT_PATH = "data/penguins_sample.csv"
OUTPUT_PATH = "output/penguins_cleaned.csv"


def extract(path):
    """Read the penguins CSV at `path` and return it as a DataFrame."""
    return pd.read_csv(path)


def transform(penguins):
    """Clean the raw data and return the cleaned DataFrame.

    Steps:
    1. Remove duplicate rows.
    2. Drop rows with missing body mass (NA) values.
    3. Convert body mass from grams to kilograms.
    """
    penguins = penguins.drop_duplicates()
    penguins = penguins.dropna(subset=["body_mass_g"])
    penguins = penguins.assign(body_mass_kg=penguins["body_mass_g"] / 1000)
    return penguins


def load(penguins, path):
    """Write the cleaned DataFrame to a CSV at `path`, creating folders."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    penguins.to_csv(path, index=False)


def main():
    """Run the full pipeline: extract, transform, load."""
    raw = extract(INPUT_PATH)
    cleaned = transform(raw)
    load(cleaned, OUTPUT_PATH)
    print(f"Read {len(raw)} rows, wrote {len(cleaned)} cleaned rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
