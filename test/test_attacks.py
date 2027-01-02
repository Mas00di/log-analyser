import pytest

from attacks import attack_kind


@pytest.mark.parametrize(
    "path, expected",
    [
        ("/files?name=../../etc/passwd", "traversal"),
        ("/.env", "secret file"),
        ("/environment", None),
        ("/files?name=..%2F..%2Fetc/passwd", "traversal"),
        ("/.git/config", "secret file"),
        ("/products?id=1%20UNION%20SELECT%201", "sql injection"),
        ("/products?id=1+union+select+1", "sql injection"),
        ("/credit-union?select=1", None),
    ],
)
def test_attack_kind(path, expected):
    assert attack_kind(path) == expected
