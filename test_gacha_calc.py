import pytest
from gacha_calc import calculate_probability

def test_single_pull():
    assert calculate_probability(1) == 0.6

def test_ninety_pulls():
    # Probabilidad acumulada sin contar el sistema de 'pity'
    assert calculate_probability(90) > 40.0

def test_negative_pulls():
    with pytest.raises(ValueError):
        calculate_probability(-5)
