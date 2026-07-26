import logging

from phantom_core.logging_setup import KeyValueFormatter


def make_record():
    return logging.LogRecord(
        "phantom_core", logging.INFO, __file__, 1, "hello %s", ("world",), None
    )


def test_formats_key_value():
    record = make_record()
    record.task = "tick"
    out = KeyValueFormatter().format(record)
    assert out.startswith("level=info msg=hello world")
    assert "task=tick" in out


def test_without_extras():
    out = KeyValueFormatter().format(make_record())
    assert out == "level=info msg=hello world"
