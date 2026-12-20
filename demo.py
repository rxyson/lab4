from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.recursion import gcd_iterative, gcd_recursive
from algorithms.sorting import bubble_sort, merge_sort
from algorithms.structures import Stack


def main() -> None:
    """Демонстрирует работу."""

    print("=== Наибольший общий делитель ===")

    print("Числа: 48 и 18")
    print("Итеративный НОД:", gcd_iterative(48, 18))
    print("Рекурсивный НОД:", gcd_recursive(48, 18))

    print("=== Сортировки ===")

    numbers = [5, -2, 8, 3, 5, 0]

    print("Исходный список:", numbers)
    print("Bubble Sort:", bubble_sort(numbers))
    print("Merge Sort:", merge_sort(numbers))
    print("Исходный список после сортировки:", numbers)

    print("=== Стек ===")

    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("Добавлены элементы: 10, 20, 30")
    print("Размер стека:", len(stack))
    print("Верхний элемент:", stack.peek())
    print("Стек содержит элементы:", bool(stack))

    while stack:
        print("Извлечён элемент:", stack.pop())

    print("Размер стека:", len(stack))
    print("Стек содержит элементы:", bool(stack))

    print("=== Генераторы данных ===")

    print("Случайный:", generate_random(10, seed=11))
    print("Отсортированный:", generate_sorted(10))
    print("Обратный:", generate_reversed(10))
    print("Почти отсортированный:", generate_nearly_sorted(10, seed=11))
    print("С дубликатами:", generate_duplicates(20, seed=11))


if __name__ == "__main__":
    main()