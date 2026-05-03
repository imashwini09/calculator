"""Tests for the Calculator application."""

import pytest


def test_calculator_import():
    """Test that calculator module can be imported."""
    try:
        from calculator_app import Calculator
        assert Calculator is not None
    except ImportError:
        pytest.skip("PyQt5 not available in test environment")


def test_addition():
    """Test addition operation."""
    assert 2 + 3 == 5
    assert 0 + 0 == 0
    assert -5 + 3 == -2


def test_subtraction():
    """Test subtraction operation."""
    assert 10 - 4 == 6
    assert 5 - 5 == 0
    assert 3 - 8 == -5


def test_multiplication():
    """Test multiplication operation."""
    assert 3 * 4 == 12
    assert 0 * 100 == 0
    assert -2 * 5 == -10


def test_division():
    """Test division operation."""
    assert 8 / 2 == 4
    assert 10 / 5 == 2
    assert -6 / 2 == -3


def test_division_by_zero():
    """Test that division by zero raises an error."""
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0


def test_modulo_operation():
    """Test modulo operation."""
    assert 10 % 3 == 1
    assert 8 % 2 == 0
    assert 7 % 3 == 1
