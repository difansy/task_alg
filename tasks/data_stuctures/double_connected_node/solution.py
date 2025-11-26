class DoubleConnectedNode:
    """
    Узел двусвязного списка.

    Атрибуты:
        value: Значение узла.
        next: Ссылка на следующий узел.
        prev: Ссылка на предыдущий узел.
    """

    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev


def solution(node: DoubleConnectedNode) -> DoubleConnectedNode:
    """
    Разворачивает двусвязный список.

    Проходит по списку, меняя местами указатели 'next' и 'prev'
    для каждого узла.

    Сложность:
    Временная: O(n), где n — количество узлов, так как каждый узел
               посещается ровно один раз.
    Пространственная: O(1), так как используется постоянное
                      количество дополнительной памяти (два указателя).

    Args:
        node: Голова исходного двусвязного списка.

    Returns:
        Голова развёрнутого двусвязного списка.
    """
    current_node = node
    new_head = None

    # Итеративно проходим по всем узлам
    while current_node:
        # 1. Сохраняем ссылку на следующий узел до изменения
        next_node = current_node.next

        # 2. Меняем местами next и prev для текущего узла
        current_node.next = current_node.prev
        current_node.prev = next_node

        # 3. Обновляем новую голову (последний посещенный узел станет первым)
        new_head = current_node

        # 4. Переходим к следующему узлу (который мы сохранили в next_node)
        current_node = next_node

    return new_head