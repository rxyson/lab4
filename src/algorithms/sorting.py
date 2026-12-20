def validate_numbers(numbers: list[int]) -> None:
    """Проверяет, что аргумент является списком целых чисел."""

    if not isinstance(numbers, list):
        raise TypeError("Аргумент должен быть списком")

    for number in numbers:
        if type(number) is not int:
            raise TypeError("Элементы списка должны быть целыми числами")


def bubble_sort(numbers: list[int]) -> list[int]:
    """Сортирует список целых чисел пузырьковым методом."""

    validate_numbers(numbers)

    result = numbers.copy()

    for i in range(len(result) - 1):
        flag = False

        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                flag = True

        if not flag:
            break

    return result



def merge(left: list[int], right: list[int]) -> list[int]:
    """Объединяет два отсортированных списка в один."""

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(numbers: list[int]) -> list[int]:
    """Сортирует список целых чисел методом слияния."""

    validate_numbers(numbers)

    if len(numbers) <= 1:
        return numbers.copy()

    mid = len(numbers) // 2

    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])

    return merge(left, right)