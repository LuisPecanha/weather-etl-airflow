import os
from pathlib import Path

def get_project_root() -> Path:
    """
    Returns the absolute path to the Airflow project root directory.
    Assumes 'src/' is a subdirectory of the root.
    """
    return Path(__file__).resolve().parents[2]