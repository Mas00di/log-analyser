from dataclasses import dataclass, field

from attacks import attack_kind
from log_entry import parse_entry


@dataclass
class LogReport:
    failed: dict[str, int] = field(default_factory=dict)
    skipped: int = 0
    attacks: list[dict] = field(default_factory=list)

    def add_line(self, line: str) -> None:
        if not line.strip():
            return
        entry = parse_entry(line)
        if entry is None:
            self.skipped += 1
            return
        if entry.is_failed_login():
            self.failed[entry.ip] = self.failed.get(entry.ip, 0) + 1
        kind = attack_kind(entry.path)
        if kind is not None:
            self.attacks.append({"ip": entry.ip, "kind": kind, "path": entry.path})

    def add_file(self, path) -> None:
        with open(path, encoding="utf-8") as f:
            for line in f:
                self.add_line(line)

    def attackers(self, limit: int = 3) -> list[str]:
        return [ip for ip, n in self.failed.items() if n >= limit]
