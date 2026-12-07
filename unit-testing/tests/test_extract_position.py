import pytest
from extract_position import extract_position

def test_extract_position_normal_input():
    line = "|update| positron location is x:21.432"

    assert extract_position(line) == "21.432"


def test_extract_position_negative_number():
    assert extract_position("position x:-12.5") == "-12.5"


def test_extract_position_integer():
    assert extract_position("position x:42") == "42"


def test_extract_position_with_whitespace():
    assert extract_position("position x: 21.432") == "21.432"


def test_extract_position_empty_string():
    assert extract_position("") is None


def test_extract_position_none_input():
    assert extract_position(None) is None


def test_extract_position_debug_message():
    assert extract_position("debug x:21.432") is None


def test_extract_position_error_message():
    assert extract_position("error x:21.432") is None


def test_extract_position_no_coordinate():
    assert extract_position("No position found") is None


def test_extract_position_invalid_coordinate():
    assert extract_position("position x:abc") is None
