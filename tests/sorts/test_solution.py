"""
Тесты для реализации быстрой сортировки.
"""
import random
from tasks.sorts.quick_sort.solution import quick_sort

def test_empty_array():
    """Проверка пустого массива."""
    assert quick_sort([]) == []

def test_single_element():
    """Проверка массива с одним элементом."""
    assert quick_sort([42]) == [42]

def test_general_case():
    """Проверка общего случая с перемешанными элементами и дубликатами."""
    input_arr = [3, 7, 9, 4, 3, 1, 8, 5]
    expected_arr = [1, 3, 3, 4, 5, 7, 8, 9]
    assert quick_sort(input_arr) == expected_arr

def test_already_sorted():
    """Проверка уже отсортированного массива."""
    input_arr = [1, 2, 3, 4, 5]
    expected_arr = [1, 2, 3, 4, 5]
    assert quick_sort(input_arr) == expected_arr

def test_reverse_sorted():
    """Проверка обратно отсортированного массива (худший случай для некоторых реализаций)."""
    input_arr = [5, 4, 3, 2, 1]
    expected_arr = [1, 2, 3, 4, 5]
    assert quick_sort(input_arr) == expected_arr

def test_with_negatives():
    """Проверка массива с отрицательными числами и нулём."""
    input_arr = [2, -1, 2, -1, 0, 100, -50]
    expected_arr = [-50, -1, -1, 0, 2, 2, 100]
    assert quick_sort(input_arr) == expected_arr

def test_stability_check_by_length():
    """Проверка корректности сортировки на большом случайном массиве."""
    input_arr = [random.randint(0, 1000) for _ in range(1000)]
    expected_arr = sorted(input_arr)
    assert quick_sort(input_arr) == expected_arr