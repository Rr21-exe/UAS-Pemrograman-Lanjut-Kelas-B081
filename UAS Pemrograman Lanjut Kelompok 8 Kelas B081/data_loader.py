"""Memuat dataset train.csv dan mengambil kolom kunci."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from config import DATA_PATH, KEY_COLUMN


def load_dataset(path: Path = DATA_PATH) -> pd.DataFrame:
    """Membaca CSV dan membuang kolom index hasil ekspor pandas."""
    df = pd.read_csv(path)
    return df.drop(columns=["Unnamed: 0"], errors="ignore")


def extract_keys(df: pd.DataFrame, column: str = KEY_COLUMN) -> list[int]:
    """Mengambil kolom kunci dalam urutan kemunculan di file (data mentah)."""
    return df[column].astype(int).tolist()
