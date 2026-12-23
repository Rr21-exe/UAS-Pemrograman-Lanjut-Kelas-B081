"""Utilitas pengukuran: penghitung operasi, waktu, dan memori."""
from __future__ import annotations

import time
import tracemalloc
from dataclasses import dataclass
from typing import Callable, TypeVar

T = TypeVar("T")


@dataclass
class OpCounter:
    """Menghitung operasi dasar algoritma sorting.

    comparisons : jumlah perbandingan dua elemen
    moves       : jumlah pemindahan/penulisan elemen (swap dihitung 1)
    """

    comparisons: int = 0
    moves: int = 0


@dataclass(frozen=True)
class SearchResult:
    """Hasil satu kali pencarian.

    found  : True jika kunci ditemukan
    probes : jumlah probe (akses elemen / perbandingan kunci)
    """

    found: bool
    probes: int


def measure_time(func: Callable[..., T], *args, **kwargs) -> tuple[T, float]:
    """Mengembalikan (hasil, waktu dalam detik)."""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    return result, elapsed


def measure_peak_memory(func: Callable[..., T], *args, **kwargs) -> tuple[T, int]:
    """Mengembalikan (hasil, puncak alokasi memori dalam byte)."""
    tracemalloc.start()
    try:
        result = func(*args, **kwargs)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return result, peak
