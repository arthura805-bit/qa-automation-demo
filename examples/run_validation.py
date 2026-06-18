"""Run the validation rules over a small synthetic dataset and print a report.

    python examples/run_validation.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from validator import Rule, validate_many  # noqa: E402

RULES = [
    Rule("id", required=True, type=int, min_value=1),
    Rule("name", required=True, type=str, pattern=r"[A-Za-z ]+"),
    Rule("score", required=True, type=int, min_value=0, max_value=100),
]

DATA = [
    {"id": 1, "name": "Alice", "score": 88},
    {"id": 2, "name": "Bob", "score": 73},
    {"id": 0, "name": "Carol", "score": 90},   # invalid id
    {"id": 4, "name": "Dan", "score": 150},    # invalid score
    {"id": 5, "score": 60},                     # missing name
]


def main() -> int:
    results = validate_many(DATA, RULES)
    passed = sum(r.ok for r in results)
    print(f"validated {len(results)} records: {passed} PASS, {len(results) - passed} FAIL\n")
    for rec, res in zip(DATA, results):
        print(f"  id={rec.get('id')!r:>6}  {res}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
