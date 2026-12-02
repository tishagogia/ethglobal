import pytest

from app.config import _parse_env_line


@pytest.mark.parametrize("line, expected", [
    ("A=1", ("A", "1")),
    ("  A = 1 ", ("A", "1")),
    ('A="hello world"', ("A", "hello world")),
    ("A='x'", ("A", "x")),
    ("export A=1", ("A", "1")),
    ("A=x=y", ("A", "x=y")),
    ("A=", ("A", "")),
    ('A="open', ("A", '"open')),
    ("# A=1", None),
    ("", None),
    ("no equals", None),
])
def test_parse_env_line(line, expected):
    assert _parse_env_line(line) == expected
