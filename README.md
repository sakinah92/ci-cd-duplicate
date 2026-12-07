# Practical Activity 3.2: CI/CD Pipeline with GitHub Actions for Duplicate Removal

## Group Members

- NUR SAKINAH BINTI ISHAK
- VITYASINI A/P SUBBARAO

## Project Overview

This project demonstrates an automated data preparation workflow using Python, Google Colab, GitHub and GitHub Actions. The objective is to remove duplicate rows from a dataset and validate the results through automated unit testing and continuous integration.

## Tools and Technologies

- Google Drive
- Google Colab
- Python
- Pandas
- Pytest
- GitHub
- GitHub Actions

## Project Structure

    ci-cd-duplicate/
    ├── .github/
    │   └── workflows/
    │       └── ci_cd_pipeline.yml
    ├── data/
    │   ├── dataset.csv
    │   └── processed_dataset.csv
    ├── src/
    │   └── main.py
    ├── tests/
    │   └── test_main.py
    ├── .gitignore
    ├── README.md
    └── requirements.txt

## Data Processing Results

| Metric | Before Processing | After Processing |
|---|---:|---:|
| Total records | 1190 | 918 |
| Total columns | 12 | 12 |
| Duplicate rows | 272 | 0 |
| Missing values | 0 | 0 |

A total of 272 duplicate rows were removed, representing a 22.86% reduction in the original dataset.

## Automated Testing

Three automated unit tests are implemented:

- test_no_duplicates: Verifies that no duplicate rows remain.
- test_record_count: Validates the expected number of records.
- test_data_integrity: Ensures that unique records and the saved output are preserved correctly.

All three automated unit tests passed successfully in Google Colab and GitHub Actions.

## CI/CD Pipeline

The GitHub Actions workflow is automatically triggered by pushes to the main branch and pull requests targeting the main branch. The pipeline installs the required dependencies and executes automated tests to validate the duplicate removal workflow.

## Reproducing the Workflow

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Generate the processed dataset:

```bash
python -c "from src.main import load_and_process_data; load_and_process_data()"
```

Run the automated tests:

```bash
pytest tests/ -v
```

## Agile Data Science Principles

This project demonstrates incremental development, version control, continuous integration, automated validation and rapid feedback. These practices support reliable, reproducible and iterative data preparation workflows.
