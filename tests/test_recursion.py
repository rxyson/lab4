import pytest

from algorithms.recursion import gcd_iterative, gcd_recursive


def test_gcd_iterative() -> None:
    """Проверка итеративной реализации НОД."""

    assert gcd_iterative(48, 18) == 6
    assert gcd_iterative(7, 13) == 1
    assert gcd_iterative(15, 15) == 15
    assert gcd_iterative(0, 10) == 10
    assert gcd_iterative(10, 0) == 10
    assert gcd_iterative(0, 0) == 0
    assert gcd_iterative(-24, 36) == 12
    assert gcd_iterative(-24, -36) == 12


def test_gcd_recursive() -> None:
    """Проверка рекурсивной реализации НОД."""

    assert gcd_recursive(48, 18) == 6
    assert gcd_recursive(7, 13) == 1
    assert gcd_recursive(15, 15) == 15
    assert gcd_recursive(0, 10) == 10
    assert gcd_recursive(10, 0) == 10
    assert gcd_recursive(0, 0) == 0
    assert gcd_recursive(-24, 36) == 12
    assert gcd_recursive(-24, -36) == 12


def test_invalid_input() -> None:
    """Проверка обработки недопустимых аргументов."""

    with pytest.raises(TypeError):
        gcd_iterative(2.5, 10)

    with pytest.raises(TypeError):
        gcd_recursive(2.5, 10)