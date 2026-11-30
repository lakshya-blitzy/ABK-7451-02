import pytest
from acme_internal_utils import round_currency

from app.calculator import add, subtract, multiply, divide, total_price


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_total_price_uses_internal_util():
    assert total_price([1.234, 2.345]) == round_currency(3.579)
