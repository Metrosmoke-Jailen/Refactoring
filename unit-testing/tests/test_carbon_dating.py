import unittest
import pytest
import math
from carbon_dating import get_age_carbon_14_dating

# Write a unit test which feed 0.35 to the function.
# The result should be '8680.34'. Does the function handles
# every possible input correctly? What if the input is zero
# or negative?
# Add the necessary logic to make sure the function handle
# every possible input properly. Then write a unit test againt
# this special case.

def test_carbon_dating_normal_input():
    result = get_age_carbon_14_dating(0.35)

    assert result == pytest.approx(8680.34, abs=0.01)


def test_carbon_dating_ratio_of_one():
    assert get_age_carbon_14_dating(1) == 0


def test_carbon_dating_zero_input():
    with pytest.raises(ValueError):
        get_age_carbon_14_dating(0)


def test_carbon_dating_negative_input():
    with pytest.raises(ValueError):
        get_age_carbon_14_dating(-0.5)


def test_carbon_dating_ratio_greater_than_one():
    with pytest.raises(ValueError):
        get_age_carbon_14_dating(1.5)


def test_carbon_dating_non_numeric_input():
    with pytest.raises(TypeError):
        get_age_carbon_14_dating("0.35")


def test_carbon_dating_non_finite_input():
    with pytest.raises(ValueError):
        get_age_carbon_14_dating(float("nan"))
