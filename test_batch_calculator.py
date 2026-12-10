from calculator import add, subtract, multiply, divide, CircleArea
from batch_calculator import process_calculation
import pytest

def test_add():
    assert process_calculation('add', 3, 5) == (('OK', 8, ''))

def test_subtract():
    assert process_calculation('subtract', 8, 4) == ('OK', 4, '')

def test_multiply():
    assert process_calculation('multiply', 4, 3) == ('OK', 12, '')

def test_divide():
    assert process_calculation('divide', 20, 4) == ('OK', 5, '')

def test_divide_by_zero():
    assert process_calculation('divide', 3, 0) == ('ERROR', '', 'DIVISION_BY_ZERO')

def test_unknown_operation():
    assert process_calculation('hello', 3, 5) == ('ERROR', '', 'UNKNOWN_OPERATION')

def test_invalid_number():
    with pytest.raises(ValueError):
        assert process_calculation('add', 'a', 'b')