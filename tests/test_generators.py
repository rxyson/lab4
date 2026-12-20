import pytest

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)


def test_generate_random() -> None:
    """Проверка размера и диапазона случайного списка."""

    result = generate_random(100, seed=11)

    assert len(result) == 100

    for number in result:
        assert -10000 <= number <= 10000


def test_generate_sorted() -> None:
    """Проверка генерации отсортированного списка."""

    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_generate_reversed() -> None:
    """Проверка генерации обратно отсортированного списка."""

    assert generate_reversed(5) == [4, 3, 2, 1, 0]


def test_generate_nearly_sorted() -> None:
    """Проверка сохранения элементов почти отсортированного списка."""

    result = generate_nearly_sorted(20, seed=11)

    assert len(result) == 20
    assert sorted(result) == generate_sorted(20)
    assert result != generate_sorted(20)


def test_generate_duplicates() -> None:
    """Проверка наличия повторяющихся элементов."""

    result = generate_duplicates(100, seed=42)

    assert len(result) == 100
    assert len(set(result)) <= 10

    for number in result:
        assert 0 <= number <= 9


def test_reproducibility() -> None:
    """Проверка воспроизводимости случайных генераторов."""

    assert generate_random(100, seed=11) == generate_random(100, seed=11)

    assert generate_nearly_sorted(100, seed=11) == generate_nearly_sorted(100, seed=11)

    assert generate_duplicates(100, seed=11) == generate_duplicates(100, seed=11)


def test_empty_generators() -> None:
    """Проверка генерации пустых списков."""

    assert generate_random(0) == []
    assert generate_sorted(0) == []
    assert generate_reversed(0) == []
    assert generate_nearly_sorted(0) == []
    assert generate_duplicates(0) == []


def test_invalid_size() -> None:
    """Проверка обработки недопустимого размера."""

    with pytest.raises(ValueError):
        generate_random(-1)

    with pytest.raises(ValueError):
        generate_sorted(-1)

    with pytest.raises(ValueError):
        generate_reversed(-1)

    with pytest.raises(ValueError):
        generate_nearly_sorted(-1)

    with pytest.raises(ValueError):
        generate_duplicates(-1)

    with pytest.raises(TypeError):
        generate_random(2.5)