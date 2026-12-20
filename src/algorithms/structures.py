class Stack:
    """Реализует стек целых чисел."""

    def __init__(self) -> None:
        """Создаёт пустой стек."""

        self._items = []

    def push(self, value: int) -> None:
        """Добавляет элемент на вершину стека."""

        self._items.append(value)

    def pop(self) -> int:
        """Извлекает и удаляет верхний элемент стека."""

        if not self._items:
            raise IndexError("Стек пуст")

        return self._items.pop()

    def peek(self) -> int:
        """Возвращает верхний элемент стека без удаления."""

        if not self._items:
            raise IndexError("Стек пуст")

        return self._items[-1]

    def __len__(self) -> int:
        """Возвращает количество элементов стека."""

        return len(self._items)

    def __bool__(self) -> bool:
        """Проверяет, содержит ли стек элементы."""

        return bool(self._items)