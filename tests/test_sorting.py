import pytest

from algorithms.sorting import bubble_sort, merge_sort


def test_bubble_sort() -> None:
    """Проверка корректности пузырьковой сортировки."""

    assert bubble_sort([]) == []
    assert bubble_sort([5]) == [5]
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert bubble_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert bubble_sort([3, 1, 3, 2]) == [1, 2, 3, 3]
    assert bubble_sort([-3, 5, 0, -1]) == [-3, -1, 0, 5]


def test_bubble_sort_original() -> None:
    """Проверка, что исходный список не изменяется."""

    numbers = [5, 3, 1]

    result = bubble_sort(numbers)

    assert numbers == [5, 3, 1]
    assert result == [1, 3, 5]


def test_bubble_sort_invalid_input() -> None:
    """Проверка обработки недопустимых типов данных."""

    with pytest.raises(TypeError):
        bubble_sort("123")

    with pytest.raises(TypeError):
        bubble_sort([1, 2.5, 3])


def test_merge_sort() -> None:
    """Проверка корректности сортировки слиянием."""

    assert merge_sort([]) == []
    assert merge_sort([5]) == [5]
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert merge_sort([3, 1, 3, 2]) == [1, 2, 3, 3]
    assert merge_sort([-3, 5, 0, -1]) == [-3, -1, 0, 5]


def test_merge_sort_original() -> None:
    """Проверка, что исходный список не изменяется."""

    numbers = [5, 3, 1]

    result = merge_sort(numbers)

    assert numbers == [5, 3, 1]
    assert result == [1, 3, 5]
    assert result is not numbers


def test_merge_sort_invalid_input() -> None:
    """Проверка обработки недопустимых типов данных."""

    with pytest.raises(TypeError):
        merge_sort("123")

    with pytest.raises(TypeError):
        merge_sort([1, 2.5, 3])