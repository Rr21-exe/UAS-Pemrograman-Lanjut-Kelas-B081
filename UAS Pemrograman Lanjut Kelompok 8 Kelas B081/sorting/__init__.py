"""Algoritma sorting: Merge Sort, Quick Sort, Heap Sort."""
from sorting.heap_sort import heap_sort
from sorting.merge_sort import merge_sort
from sorting.quick_sort import quick_sort

SORT_ALGORITHMS = {
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}

__all__ = ["merge_sort", "quick_sort", "heap_sort", "SORT_ALGORITHMS"]
