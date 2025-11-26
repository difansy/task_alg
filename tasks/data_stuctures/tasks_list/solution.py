from typing import Any, Optional


class Node:
    """
    Узел односвязного списка.
    """

    def __init__(self, value: Any, next_item: Optional['Node'] = None):
        self.value = value
        self.next_item = next_item


def solution(node: Node) -> None:
    """
    Печатает все элементы односвязного списка, каждый с новой строки.

    Алгоритмическая сложность:
        Time: O(n) - проходим по каждому узлу ровно один раз.
        Space: O(1) - используем только одну переменную для итерации.
    """
    current_node: Optional[Node] = node

    while current_node is not None:
        print(current_node.value)
        current_node = current_node.next_item