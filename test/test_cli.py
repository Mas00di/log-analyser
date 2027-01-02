import json

import pytest

from cli import main


@pytest.fixture
def log_file(tmp_path):
    path = tmp_path / "test.log"
    path.write_text("10.0.0.7 POST /login 401\n" * 3, encoding="utf-8")
    return str(path)


def test_attackers_found(log_file):
    assert main([log_file]) == 1


def test_higher_limit(log_file):
    assert main([log_file, "--limit", "4"]) == 0


def test_missing_file(tmp_path):
    assert main([str(tmp_path / "missing.log")]) == 2


def test_json(log_file, capsys):
    main([log_file, "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["attackers"] == ["10.0.0.7"]


def test_limit_zero(log_file):
    with pytest.raises(SystemExit) as error:
        main([log_file, "--limit", "0"])
    assert error.value.code == 2


def test_not_text(tmp_path):
    path = tmp_path / "bad.log"
    path.write_bytes(b"\xff\xfe")
    assert main([str(path)]) == 2


def test_attack_gives_exit_code_1(tmp_path):
    path = tmp_path / "attack.log"
    path.write_text("10.0.0.7 GET /.env 404\n", encoding="utf-8")
    assert main([str(path)]) == 1
