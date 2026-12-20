import random


def validate_size(size: int) -> None:
    """Проверяет корректность размера генерируемого списка."""

    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")


def generate_random(size: int, seed: int | None = None) -> list[int]:
    """Генерирует список случайных целых чисел."""

    validate_size(size)

    rng = random.Random(seed)

    result = []

    for i in range(size):
        result.append(rng.randint(-10000, 10000))

    return result


def generate_sorted(size: int) -> list[int]:
    """Генерирует список чисел в порядке возрастания."""

    validate_size(size)

    return list(range(size))


def generate_reversed(size: int) -> list[int]:
    """Генерирует список чисел в порядке убывания."""

    validate_size(size)

    return list(range(size - 1, -1, -1))


def generate_nearly_sorted(size: int, seed: int | None = None) -> list[int]:
    """Генерирует почти отсортированный список."""

    validate_size(size)

    rng = random.Random(seed)

    result = generate_sorted(size)

    if size < 2:
        return result

    swaps = max(1, size // 10)

    for j in range(swaps):
        i = rng.randint(0, size - 2)

        result[i], result[i + 1] = result[i + 1], result[i]

    return result


def generate_duplicates(size: int, seed: int | None = None) -> list[int]:
    """Генерирует список с большим количеством повторяющихся чисел."""

    validate_size(size)

    rng = random.Random(seed)

    result = []

    for i in range(size):
        result.append(rng.randint(0, 9))

    return result