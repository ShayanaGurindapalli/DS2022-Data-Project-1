"""Tests for the penguins ETL pipeline."""

from pathlib import Path

import pandas as pd
import pytest
from pandas.testing import assert_frame_equal

from penguins import extract, load, transform

ROOT = Path(__file__).parent.parent

# Five data rows: row 3 duplicates row 2, row 4 has no body mass.
SAMPLE_CSV = """species,island,body_mass_g,sex
Adelie,Torgersen,3750,male
Adelie,Torgersen,3800,female
Adelie,Torgersen,3800,female
Gentoo,Biscoe,,female
Chinstrap,Dream,4000,male
"""


@pytest.fixture
def sample_csv(tmp_path):
    """Write the small fixed CSV to a temporary folder and return its path."""
    path = tmp_path / "sample.csv"
    path.write_text(SAMPLE_CSV)
    return path


def test_extract_reads_expected_rows_and_columns(sample_csv):
    """A known CSV gives 5 rows with the expected column names."""
    df = extract(sample_csv)
    assert len(df) == 5
    assert list(df.columns) == ["species", "island", "body_mass_g", "sex"]
    assert df.loc[0, "species"] == "Adelie"


def test_transform_dedupes_and_converts_to_kg(sample_csv):
    """Duplicate removed, NA row removed, 3750 g becomes 3.75 kg."""
    result = transform(extract(sample_csv))
    assert len(result) == 3
    assert result["body_mass_kg"].tolist() == pytest.approx([3.75, 3.8, 4.0])


def test_transform_drops_row_with_missing_body_mass(sample_csv):
    """The Gentoo row with a blank body mass is rejected."""
    result = transform(extract(sample_csv))
    assert "Gentoo" not in result["species"].tolist()
    assert result["body_mass_g"].notna().all()


def test_load_saves_expected_columns_and_values(sample_csv, tmp_path):
    """The saved CSV has the expected columns and values, in a new folder."""
    cleaned = transform(extract(sample_csv))
    out_path = tmp_path / "new_folder" / "result.csv"

    load(cleaned, out_path)

    saved = pd.read_csv(out_path)
    assert list(saved.columns) == ["species", "island", "body_mass_g", "sex", "body_mass_kg"]
    assert saved["body_mass_kg"].tolist() == pytest.approx([3.75, 3.8, 4.0])


def test_full_pipeline_matches_expected_output(tmp_path):
    """Running the real sample through extract, transform, load matches the
    hand-verified expected file."""
    out_path = tmp_path / "penguins_results.csv"

    load(transform(extract(ROOT / "data" / "penguins_sample.csv")), out_path)

    expected = pd.read_csv(ROOT / "tests" / "expected_penguins_cleaned.csv")
    assert_frame_equal(pd.read_csv(out_path), expected)
