import re
from dataclasses import dataclass

REAL_LINE = re.compile(r'(\S+) \S+ \S+ \[[^\]]+\] "(\S+) (\S+) [^"]+" (\d{3})')


@dataclass
class LogEntry:
    ip: str
    method: str
    path: str
    status: int

    def is_failed_login(self) -> bool:
        path = self.path.split("?")[0]
        return self.method == "POST" and path == "/login" and self.status == 401


def parse_entry(line: str) -> LogEntry | None:
    match = REAL_LINE.match(line)
    if match:
        parts = match.groups()
    else:
        parts = line.split()
    if len(parts) != 4:
        return None
    ip, method, path, status = parts
    try:
        status_code = int(status)
    except ValueError:
        return None
    return LogEntry(ip, method, path, status_code)
