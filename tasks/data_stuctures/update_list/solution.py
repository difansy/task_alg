from typing import Optional


class Node:
    """
    Класс узла односвязного списка.
    Определен в соответствии с условием задачи.
    """

    def __init__(self, value, next_item=None):
        self.value = value
        self.next_item = next_item


def solution(node: Node, idx: int) -> Optional[Node]:
    """
    Удаляет элемент из односвязного списка по заданному индексу.

    Args:
        node: Голова односвязного списка.
        idx: Индекс удаляемого элемента (0-based).

    Returns:
        Голова обновленного списка. Возвращает None, если список стал пустым.

    Raises:
        IndexError: Если индекс выходит за пределы списка.
        ValueError: Если индекс отрицательный.

    Time Complexity: O(N) - в худшем случае проход до конца списка.
    Space Complexity: O(1) - изменения происходят in-place.
    """
    if idx < 0:
        raise ValueError("Index must be non-negative")

    # Случай 1: Удаление головы списка (idx == 0)
    if idx == 0:
        return node.next_item

    current = node
    # Ищем узел, предшествующий удаляемому (idx - 1)
    for _ in range(idx - 1):
        if current.next_item is None:
            raise IndexError("List index out of range")
        current = current.next_item

    # Проверяем, существует ли элемент, который нужно удалить
    if current.next_item is None:
        raise IndexError("List index out of range")

    # Удаляем узел: перекидываем ссылку через один элемент
    node_to_remove = current.next_item
    current.next_item = node_to_remove.next_item

    # Опционально: очищаем ссылку удаленного узла (garbage collection friendly)
    node_to_remove.next_item = None

    return node