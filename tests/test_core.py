import pytest

from phantom_core.core import parse_interval


def test_parses_seconds():
    assert parse_interval("30s") == 30


def test_parses_minutes():
    assert parse_interval("5m") == 300


def test_parses_hours():
    assert parse_interval("2h") == 7200


@pytest.mark.parametrize("bad", ["10x", "0s", "-5m", ""])
def test_rejects_invalid(bad):
    with pytest.raises(ValueError):
        parse_interval(bad)
