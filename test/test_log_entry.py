import pytest

from log_entry import LogEntry, parse_entry


def test_good_line():
    entry = parse_entry("192.168.1.5 POST /login 401")
    assert entry == LogEntry("192.168.1.5", "POST", "/login", 401)


@pytest.mark.parametrize(
    "line",
    [
        "",
        "broken line",
        "10.0.0.7 POST /login",
        "10.0.0.7 POST /login 401 extra",
        "10.0.0.7 POST /login abc",
    ],
)
def test_broken_line(line):
    assert parse_entry(line) is None


@pytest.mark.parametrize(
    "line, expected",
    [
        ("10.0.0.7 POST /login 401", True),
        ("10.0.0.7 GET /login 401", False),
        ("10.0.0.7 POST /admin/login 401", False),
        ("10.0.0.7 POST /login 200", False),
        ("10.0.0.7 POST /login?next=/home 401", True),
        ("10.0.0.7 POST /login-help 401", False),
    ],
)
def test_is_failed_login(line, expected):
    assert parse_entry(line).is_failed_login() == expected


REAL = '203.0.113.5 - - [01/Jan/2027:10:00:00 +0100] "POST /login HTTP/1.1" 401 532'


def test_real_line():
    assert parse_entry(REAL) == LogEntry("203.0.113.5", "POST", "/login", 401)


@pytest.mark.parametrize(
    "line",
    [
        REAL.replace("401", "abc"),
        REAL.replace("[01/Jan/2027:10:00:00 +0100] ", ""),
        REAL.replace("POST /login HTTP/1.1", "-"),
    ],
)
def test_broken_real_line(line):
    assert parse_entry(line) is None
