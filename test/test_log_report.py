import pytest

from log_report import LogReport

FAILED = "10.0.0.7 POST /login 401"


@pytest.fixture
def report():
    return LogReport()


def test_two_failed_logins(report):
    for _ in range(2):
        report.add_line(FAILED)
    assert report.attackers() == []


def test_three_failed_logins(report):
    for _ in range(3):
        report.add_line(FAILED)
    assert "10.0.0.7" in report.attackers()


def test_blank_and_broken_line(report):
    report.add_line("")
    report.add_line("broken line")
    assert report.skipped == 1


def test_add_file(report, tmp_path):
    log_file = tmp_path / "access.log"
    log_file.write_text(f"{FAILED}\n\nbroken line\n{FAILED}\n", encoding="utf-8")
    report.add_file(log_file)
    assert report.failed == {"10.0.0.7": 2}
    assert report.skipped == 1


def test_attack_is_saved(report):
    report.add_line("10.0.0.7 GET /.env 404")
    assert report.attacks == [
        {"ip": "10.0.0.7", "kind": "secret file", "path": "/.env"}
    ]
