import unittest
from unittest import mock
import pytest
import math
from calculate_grades import *

def test_calculate_stat_normal_grades():
    mean, sd = calculate_stat([70, 80, 90])

    assert mean == 80
    assert sd == pytest.approx(8.165, abs=0.001)


def test_calculate_stat_identical_grades():
    mean, sd = calculate_stat([100, 100, 100])

    assert mean == 100
    assert sd == 0


def test_calculate_stat_single_grade():
    mean, sd = calculate_stat([85])

    assert mean == 85
    assert sd == 0


def test_calculate_stat_empty_list():
    with pytest.raises(ValueError):
        calculate_stat([])


def test_read_input(monkeypatch):
    inputs = iter(["70", "80", "90", "60", "100"])

    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    assert read_input() == [70, 80, 90, 60, 100]


def test_print_stat(capsys):
    print_stat(80, 8.165)

    captured = capsys.readouterr()

    assert "Grade Statistics" in captured.out
    assert "80" in captured.out
    assert "8.165" in captured.out
    assert "END" in captured.out


def test_display_grade_stat(monkeypatch, capsys):
    inputs = iter(["70", "80", "90", "60", "100"])

    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    display_grade_stat()

    captured = capsys.readouterr()

    assert "Grade Statistics" in captured.out
    assert "80.0" in captured.out
    assert "END" in captured.out
