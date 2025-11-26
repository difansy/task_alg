"""
Реализация алгоритма быстрой сортировки (Quicksort).
Сортировка происходит по возрастанию.
"""
from typing import List

def quick_sort(arr: List[int]) -> List[int]:
    """
    Выполняет быструю сортировку списка целых чисел.

    :param arr: Список целых чисел для сортировки.
    :return: Новый отсортированный список.
    """
    # Базовый случай: пустой список или список из одного элемента уже отсортирован
    if len(arr) <= 1:
        return arr[:] # Возвращаем копию, чтобы соответствовать требованию "вернуть новый массив"

    # Выбор опорного элемента (pivot). Выбираем элемент из середины для лучшей средней производительности.
    pivot = arr[len(arr) // 2]

    # Создание подсписков
    # elements < pivot
    less = [x for x in arr if x < pivot]
    # elements = pivot
    equal = [x for x in arr if x == pivot]
    # elements > pivot
    greater = [x for x in arr if x > pivot]

    # Рекурсивный вызов и объединение результатов
    return quick_sort(less) + equal + quick_sort(greater)