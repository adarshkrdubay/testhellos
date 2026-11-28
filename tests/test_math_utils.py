import pytest

from testhellos import add, divide


def test_add_floats():
    assert add(2.5, 3.5) == 6.0


def test_add_invalid_input():
    with pytest.raises(TypeError):
        add("10", 20)


def test_boolean_is_not_a_number():
    with pytest.raises(TypeError):
        add(True, 10)


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
