import sys
import os
import pandas as pd

sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '../src')
))

from main import load_and_process_data

def test_no_duplicates(tmp_path):
    df = load_and_process_data(
        "data/dataset.csv",
        tmp_path / "test_processed_dataset.csv"
    )
    assert df.duplicated().sum() == 0, "Duplicate rows were not fully removed"

def test_record_count(tmp_path):
    original_df = pd.read_csv("data/dataset.csv")
    processed_df = load_and_process_data(
        "data/dataset.csv",
        tmp_path / "test_processed_dataset.csv"
    )
    expected_rows = len(original_df) - original_df.duplicated().sum()
    assert len(processed_df) == expected_rows, "Incorrect record count"

def test_data_integrity(tmp_path):
    original_df = pd.read_csv("data/dataset.csv")
    output_path = tmp_path / "test_processed_dataset.csv"

    processed_df = load_and_process_data(
        "data/dataset.csv", output_path
    )

    expected_df = original_df.drop_duplicates().reset_index(drop=True)

    pd.testing.assert_frame_equal(
        processed_df.reset_index(drop=True), expected_df
    )

    pd.testing.assert_frame_equal(
        pd.read_csv(output_path), expected_df
    )
