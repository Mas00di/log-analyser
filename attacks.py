import re
from urllib.parse import unquote_plus


def attack_kind(path: str) -> str | None:
    text = unquote_plus(path).lower()
    if "../" in text:
        return "traversal"
    if "/.env" in text or "/.git" in text:
        return "secret file"
    if re.search(r"union\s+select", text):
        return "sql injection"
    return None
