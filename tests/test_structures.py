import pytest

from algorithms.structures import Stack


def test_stack_push_pop() -> None:
    """Проверка добавления и извлечения элементов."""

    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10


def test_stack_peek() -> None:
    """Проверка просмотра верхнего элемента без его удаления."""

    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.peek() == 20
    assert len(stack) == 2


def test_stack_len() -> None:
    """Проверка количества элементов стека."""

    stack = Stack()

    assert len(stack) == 0

    stack.push(10)
    stack.push(20)

    assert len(stack) == 2

    stack.pop()

    assert len(stack) == 1


def test_stack_bool() -> None:
    """Проверка логического значения пустого и непустого стека."""

    stack = Stack()

    assert not bool(stack)

    stack.push(10)

    assert bool(stack)

    stack.pop()

    assert not bool(stack)


def test_empty_stack() -> None:
    """Проверка возникновения исключений при работе с пустым стеком."""

    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()

    with pytest.raises(IndexError):
        stack.peek()