from tasks.sorts.bubble_sort.solution import bubble_sort


def test_already_sorted_array():
    """Проверка случая, когда массив уже отсортирован."""
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [[1, 2, 3, 4, 5]]
    assert bubble_sort(input_arr) == expected_output


def test_reverse_sorted_array():
    """Проверка массива, отсортированного в обратном порядке."""
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [
        [4, 3, 2, 1, 5],
        [3, 2, 1, 4, 5],
        [2, 1, 3, 4, 5],
        [1, 2, 3, 4, 5],
    ]
    assert bubble_sort(input_arr) == expected_output


def test_example_from_task():
    """Проверка первого примера из условия задачи."""
    input_arr = [3, 7, 9, 4, 3, 1, 8, 5]
    expected_output = [
        [3, 7, 4, 3, 1, 8, 5, 9],
        [3, 4, 3, 1, 7, 5, 8, 9],
        [3, 3, 1, 4, 5, 7, 8, 9],
        [3, 1, 3, 4, 5, 7, 8, 9],
        [1, 3, 3, 4, 5, 7, 8, 9],
    ]
    assert bubble_sort(input_arr) == expected_output


def test_array_with_duplicates():
    """Проверка массива с повторяющимися элементами."""
    input_arr = [3, 1, 3, 2, 1]
    expected_output = [
        [1, 3, 2, 1, 3],
        [1, 2, 1, 3, 3],
        [1, 1, 2, 3, 3],
    ]
    assert bubble_sort(input_arr) == expected_output


def test_array_with_negative_numbers():
    """Проверка массива с отрицательными числами."""
    input_arr = [-5, 0, -1, 3]
    expected_output = [
        [-5, -1, 0, 3],
        [-5, -1, 0, 3],  # На втором проходе обмена не будет, но флаг сработает
    ]
    # На самом деле, должно быть только:
    expected_output_optimized = [[-5, -1, 0, 3]]
    # В реализации выше, если обмена не было в проходе, он прерывается.
    # Проверим, что прерывание работает правильно для этого случая.
    assert bubble_sort(input_arr) == expected_output_optimized


def test_two_elements_swap():
    """Проверка массива из двух элементов, требующих обмена."""
    input_arr = [2, 1]
    expected_output = [[1, 2]]
    assert bubble_sort(input_arr) == expected_output


def test_two_elements_no_swap():
    """Проверка массива из двух элементов, не требующих обмена."""
    input_arr = [1, 2]
    expected_output = [[1, 2]]
    assert bubble_sort(input_arr) == expected_output