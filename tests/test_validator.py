"""Tests for qa-automation-demo. Runs under pytest or standalone."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from validator import Rule, validate, validate_many  # noqa: E402

RULES = [
    Rule("id", required=True, type=int, min_value=1),
    Rule("name", required=True, type=str, pattern=r"[A-Za-z ]+"),
    Rule("score", required=True, type=int, min_value=0, max_value=100),
    Rule("email", required=False, pattern=r"[^@]+@[^@]+\.[^@]+"),
]


def test_valid_record_passes():
    rec = {"id": 1, "name": "Arthur", "score": 90, "email": "a@b.de"}
    assert validate(rec, RULES).ok is True


def test_missing_required_field_fails():
    res = validate({"id": 1, "score": 50}, RULES)
    assert res.ok is False
    assert any("name" in v for v in res.violations)


def test_out_of_range_fails():
    res = validate({"id": 1, "name": "X", "score": 200}, RULES)
    assert res.ok is False
    assert any("max" in v for v in res.violations)


def test_wrong_type_fails():
    res = validate({"id": "one", "name": "X", "score": 10}, RULES)
    assert res.ok is False
    assert any("expected int" in v for v in res.violations)


def test_pattern_fails():
    res = validate({"id": 1, "name": "X", "score": 10, "email": "not-an-email"}, RULES)
    assert res.ok is False
    assert any("email" in v for v in res.violations)


def test_regression_batch():
    # A small regression fixture: 3 good, 2 bad.
    records = [
        {"id": 1, "name": "A", "score": 10},
        {"id": 2, "name": "B", "score": 100},
        {"id": 3, "name": "C", "score": 0},
        {"id": 0, "name": "D", "score": 10},   # id < 1
        {"id": 5, "name": "E", "score": 101},  # score > 100
    ]
    results = validate_many(records, RULES)
    assert [r.ok for r in results] == [True, True, True, False, False]


def _run_standalone() -> int:
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
            except AssertionError as exc:  # pragma: no cover
                failures += 1
                print("FAIL:", name, exc)
    print("PASS" if failures == 0 else f"{failures} FAILED")
    return failures


if __name__ == "__main__":
    raise SystemExit(_run_standalone())
