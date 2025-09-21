import pytest
from examples.math_ops import soma, divide

def test_soma_casos_basicos():
    assert soma(1, 2) == 3
    assert soma(-1, 1) == 0

def test_divide_casos_basicos():
    assert divide(6, 3) == 2

def test_divide_por_zero_deve_levantar():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
