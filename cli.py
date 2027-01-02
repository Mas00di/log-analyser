import argparse
import json
import sys

from log_report import LogReport


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find failed logins in a server log")
    parser.add_argument("path", help="the log file")
    parser.add_argument(
        "--limit", type=int, default=3, help="failed logins to count as an attacker"
    )
    parser.add_argument("--json", action="store_true", help="print only JSON")
    args = parser.parse_args(argv)

    if args.limit < 1:
        parser.error("--limit must be 1 or more")

    report = LogReport()
    try:
        report.add_file(args.path)
    except OSError as error:
        print(f"Cannot read {args.path}: {error.strerror}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print(f"Not a text file: {args.path}", file=sys.stderr)
        return 2

    attackers = report.attackers(args.limit)

    if args.json:
        data = {
            "failed": report.failed,
            "skipped": report.skipped,
            "attackers": attackers,
            "attacks": report.attacks,
        }
        print(json.dumps(data, indent=2))
    else:
        for ip in attackers:
            print(f"{ip}: {report.failed[ip]} failed logins")
        for attack in report.attacks:
            print(f"{attack['ip']}: {attack['kind']}")
        print("Skipped lines:", report.skipped)

    return 1 if attackers or report.attacks else 0


if __name__ == "__main__":
    sys.exit(main())
