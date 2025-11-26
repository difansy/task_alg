from tasks.data_stuctures.double_connected_node.solution import solution, DoubleConnectedNode


# Вспомогательная функция для создания списка и проверки его после разворота
def create_list(values):
    """Создает двусвязный список из списка значений."""
    if not values:
        return None

    nodes = [DoubleConnectedNode(value) for value in values]

    for i in range(len(nodes)):
        if i > 0:
            nodes[i].prev = nodes[i - 1]
        if i < len(nodes) - 1:
            nodes[i].next = nodes[i + 1]

    return nodes[0]


def check_reversed_list(head, expected_values):
    """Проверяет корректность развёрнутого списка."""
    current_node = head

    # Проверяем значения и next-связи
    for expected_value in expected_values:
        assert current_node is not None
        assert current_node.value == expected_value
        current_node = current_node.next
    assert current_node is None  # Проверка, что список закончился

    # Проверяем prev-связи
    current_node = head
    prev_node = None
    while current_node:
        assert current_node.prev is prev_node
        prev_node = current_node
        current_node = current_node.next


# --- Тест-кейсы ---

def test_reversing_list_of_one_element():
    """Тест: Список из одного элемента."""
    head = create_list([10])
    new_head = solution(head)

    check_reversed_list(new_head, [10])


def test_reversing_list_of_four_elements():
    """Тест: Список из четырех элементов (основной сценарий)."""
    original_values = [1, 2, 3, 4]
    head = create_list(original_values)
    new_head = solution(head)

    check_reversed_list(new_head, [4, 3, 2, 1])


def test_reversing_list_of_two_elements():
    """Тест: Список из двух элементов (граничный случай)."""
    original_values = ["A", "B"]
    head = create_list(original_values)
    new_head = solution(head)

    check_reversed_list(new_head, ["B", "A"])


def test_reversing_list_with_mixed_values():
    """Тест: Список с разными типами значений."""
    original_values = [True, 123, "Test", 4.5]
    head = create_list(original_values)
    new_head = solution(head)

    check_reversed_list(new_head, [4.5, "Test", 123, True])


def test_large_list_reversing():
    """Тест: Список с большим количеством элементов (проверка O(n) сложности)."""
    # Максимальная длина по условию - 1000, берем чуть меньше
    list_size = 500
    original_values = list(range(list_size))
    head = create_list(original_values)

    # Проверка, что решение работает за разумное время (O(n))
    import time
    start_time = time.time()
    new_head = solution(head)
    end_time = time.time()

    # Ожидаемое время выполнения очень малое для 500 элементов,
    # но это гарантирует, что нет скрытого O(n^2)
    assert (end_time - start_time) < 0.1

    check_reversed_list(new_head, list(range(list_size - 1, -1, -1)))