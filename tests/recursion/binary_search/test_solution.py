from tasks.recursion.binary_search.solution import binary_search


def test_target_found_first():
    """Проверка, когда цель находится на первой позиции."""
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 1) == 0


def test_target_found_last():
    """Проверка, когда цель находится на последней позиции."""
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 5) == 4


def test_target_found_middle():
    """Проверка, когда цель находится в середине массива."""
    arr = [10, 20, 30, 40, 50, 60]
    # Должен найти 30 или 40 (индексы 2 или 3)
    result = binary_search(arr, 30)
    assert result == 2

    # Проверка на нечетном массиве
    result = binary_search([1, 2, 3, 4, 5], 3)
    assert result == 2


def test_target_not_found():
    """Проверка, когда цель отсутствует (находится между элементами)."""
    arr = [1, 3, 5, 7, 9]
    assert binary_search(arr, 2) == -1
    assert binary_search(arr, 0) == -1  # Меньше всех
    assert binary_search(arr, 10) == -1  # Больше всех


def test_empty_array():
    """Проверка граничного случая: пустой массив."""
    assert binary_search([], 10) == -1


def test_duplicates():
    """Проверка наличия дубликатов. Индекс может быть любой из совпадающих."""
    arr = [1, 2, 2, 2, 5, 8]
    target = 2
    result = binary_search(arr, target)
    # Результат должен быть одним из индексов, где лежит 2 (1, 2, или 3)
    assert arr[result] == target
    assert 1 <= result <= 3

    # Пример из задачи:
    arr_example = [1, 2, 2, 4, 7]
    assert binary_search(arr_example, 2) in (1, 2)