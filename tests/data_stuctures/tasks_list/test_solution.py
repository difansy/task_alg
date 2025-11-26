from tasks.data_stuctures.tasks_list.solution import Node, solution


def create_linked_list(elements: list) -> Node:
    """Вспомогательная функция для быстрого создания списка из массива значений."""
    if not elements:
        raise ValueError("List must contain at least one element per task requirements")

    head = Node(elements[0])
    current = head
    for value in elements[1:]:
        new_node = Node(value)
        current.next_item = new_node
        current = new_node
    return head


def test_single_element(capsys):
    """
    Тест 1: Список из одного элемента.
    Проверяет базовую работоспособность.
    """
    node = Node("single")
    solution(node)

    captured = capsys.readouterr()
    assert captured.out == "single\n"


def test_multiple_strings(capsys):
    """
    Тест 2: Список из нескольких строковых элементов.
    Проверяет корректность переходов next_item.
    """
    elements = ["node0", "node1", "node2"]
    head = create_linked_list(elements)

    solution(head)

    captured = capsys.readouterr()
    expected_output = "node0\nnode1\nnode2\n"
    assert captured.out == expected_output


def test_integers(capsys):
    """
    Тест 3: Список целых чисел.
    Проверяет работу с типами отличными от строк (print вызывает str() неявно).
    """
    elements = [1, 2, 3, 4, 5]
    head = create_linked_list(elements)

    solution(head)

    captured = capsys.readouterr()
    expected_output = "1\n2\n3\n4\n5\n"
    assert captured.out == expected_output


def test_mixed_types(capsys):
    """
    Тест 4: Смешанные типы данных.
    Проверяет универсальность поля value.
    """
    head = Node(1, Node("string", Node(3.14)))

    solution(head)

    captured = capsys.readouterr()
    expected_output = "1\nstring\n3.14\n"
    assert captured.out == expected_output


def test_large_list_complexity(capsys):
    """
    Тест 5: Максимальный размер списка (5000 элементов).
    Проверяет алгоритмическую сложность и отсутствие переполнения стека
    (если бы использовалась рекурсия).
    """
    count = 5000
    elements = list(range(count))
    head = create_linked_list(elements)

    solution(head)

    captured = capsys.readouterr()
    output_lines = captured.out.strip().split('\n')

    assert len(output_lines) == count
    assert output_lines[0] == "0"
    assert output_lines[-1] == "4999"