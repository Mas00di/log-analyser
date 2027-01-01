# Log analyser

A command-line tool that reads a web server log and reports IP addresses with many failed logins.

## Install

You need Python 3.10 or newer. The tool itself needs no extra packages. pytest is only for the tests.

```bash
python -m venv .venv
source .venv/Scripts/activate    # Windows with Git Bash
python -m pip install -r requirements.txt
```

On Mac or Linux, use `source .venv/bin/activate`.

## Use

Each line of the log has four parts: `IP METHOD PATH STATUS`.

```bash
python cli.py sample.log
```

```
203.0.113.9: 4 failed logins
Skipped lines: 1
```

| Option | What it does |
| --- | --- |
| `--limit 5` | Report an IP from 5 failed logins (default: 3) |
| `--json` | Print only JSON, for other programs |

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | No attackers found |
| 1 | Attackers found |
| 2 | The file can't be read, or an option is wrong |

## Tests

```bash
python -m pytest
```

All IP addresses in `sample.log` are made up.
