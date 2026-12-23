"""Aturan urutan yang dipakai bersama oleh semua algoritma sorting."""
from __future__ import annotations

from typing import Any


def comes_after(a: Any, b: Any, descending: bool = False) -> bool:
    """True jika elemen `a` harus diletakkan SETELAH elemen `b` di hasil akhir.

    - Ascending  : a harus setelah b jika a > b
    - Descending : a harus setelah b jika a < b
    """
    return a < b if descending else a > b
