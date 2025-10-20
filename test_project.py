from project import calculate_bmi, interpret_bmi, get_health_tip
import pytest

def test_calculate_bmi():
    assert calculate_bmi(70, 1.75) == 22.86
    assert calculate_bmi(50, 1.60) == 19.53
    with pytest.raises(ValueError):
        calculate_bmi(-50, 1.70)

def test_interpret_bmi():
    assert "underweight" in interpret_bmi(17, "female").lower()
    assert "normal" in interpret_bmi(22, "male").lower()
    assert "overweight" in interpret_bmi(27, "female").lower()
    with pytest.raises(ValueError):
        interpret_bmi(22, "other")

def test_get_health_tip():
    assert "protein" in get_health_tip(17).lower()
    assert "balanced" in get_health_tip(22).lower()
    assert "walking" in get_health_tip(27).lower()
