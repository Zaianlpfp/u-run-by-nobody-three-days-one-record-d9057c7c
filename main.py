"""Print the stamped work record exactly as it was kept.
The text lives beside this script and is written verbatim,
so the judged record is reproduced without retyping it.
"""
import sys
from pathlib import Path

RECORD_NAME = "the_record.txt"

def record_path() -> Path:
    return Path(__file__).resolve().parent / RECORD_NAME

def main() -> int:
    path = record_path()
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: record file not found: {path}", file=sys.stderr)
        print(f"expected {RECORD_NAME} beside main.py", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot read {RECORD_NAME}: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    sys.stdout.flush()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
