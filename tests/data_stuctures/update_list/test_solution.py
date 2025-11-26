import pytest
from typing import List, Optional
from tasks.data_stuctures.update_list.solution import solution, Node


# --- Вспомогательные функции для тестов ---

def create_linked_list(values: List) -> Optional[Node]:
    """Создает связный список из списка значений."""
    if not values:
        return None
    # Создаем список с конца, чтобы вкладывать узлы друг в друга
    head = None
    for val in reversed(values):
        head = Node(val, head)
    return head


def linked_list_to_list(node: Optional[Node]) -> List:
    """Преобразует связный список обратно в список значений Python."""
    result = []
    current = node
    while current:
        result.append(current.value)
        current = current.next_item
    return result


# --- Тесты ---

def test_remove_middle_element():
    """Тест кейс 1: Удаление элемента из середины списка."""
    # Input: 0 -> 1 -> 2 -> 3, remove idx 2 (val 2)
    head = create_linked_list([0, 1, 2, 3])
    new_head = solution(head, 2)

    result = linked_list_to_list(new_head)
    assert result == [0, 1, 3]


def test_remove_head():
    """Тест кейс 2: Удаление первого элемента (головы)."""
    # Input: 'a' -> 'b' -> 'c', remove idx 0
    head = create_linked_list(['a', 'b', 'c'])
    new_head = solution(head, 0)

    result = linked_list_to_list(new_head)
    assert result == ['b', 'c']


def test_remove_tail():
    """Тест кейс 3: Удаление последнего элемента."""
    # Input: 10 -> 20 -> 30, remove idx 2
    head = create_linked_list([10, 20, 30])
    new_head = solution(head, 2)

    result = linked_list_to_list(new_head)
    assert result == [10, 20]


def test_remove_single_element():
    """Тест кейс 4: Удаление единственного элемента в списке."""
    # Input: 99, remove idx 0
    head = create_linked_list([99])
    new_head = solution(head, 0)

    assert new_head is None
    assert linked_list_to_list(new_head) == []


def test_index_out_of_bounds_positive():
    """Тест кейс 5: Попытка удаления по индексу больше длины списка."""
    head = create_linked_list([1, 2, 3])
    # Индекс 3 не существует (макс индекс 2)
    with pytest.raises(IndexError):
        solution(head, 3)

    # Индекс сильно больше длины
    with pytest.raises(IndexError):
        solution(head, 100)


def test_index_negative():
    """Тест кейс 6: Отрицательный индекс."""
    head = create_linked_list([1, 2, 3])
    with pytest.raises(ValueError):
        solution(head, -1)


def test_structure_integrity():
    """
    Тест кейс 7: Проверка ссылочной целостности.
    Убеждаемся, что мы не создаем новые узлы, а меняем ссылки существующих.
    """
    node3 = Node("node3", None)
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)

    # Удаляем node1 (индекс 1)
    new_head = solution(node0, 1)

    assert new_head is node0
    assert new_head.next_item is node2
    assert new_head.next_item.next_item is node3
    assert new_head.next_item.next_item.next_item is None