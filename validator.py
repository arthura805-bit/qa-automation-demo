"""qa-automation-demo — a tiny, declarative record-validation engine.

Demonstrates QA/test-automation building blocks: declarative validation rules,
a clear violation report, and a pytest suite with regression examples.

Standard library only. Synthetic data only. No proprietary code or data.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Callable, Optional


@dataclass(frozen=True)
class Rule:
    """A single validation rule for one field."""

    field: str
    required: bool = False
    type: Optional[type] = None
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    pattern: Optional[str] = None
    predicate: Optional[Callable[[Any], bool]] = None
    message: Optional[str] = None

    def check(self, record: dict[str, Any]) -> list[str]:
        """Return a list of violation messages for this rule (empty = ok)."""
        out: list[str] = []
        present = self.field in record
        if not present:
            if self.required:
                out.append(f"{self.field}: required field missing")
            return out
        value = record[self.field]
        if self.type is not None and not isinstance(value, self.type):
            out.append(
                f"{self.field}: expected {self.type.__name__}, got {type(value).__name__}"
            )
            return out  # further checks are unreliable on a wrong type
        if self.min_value is not None and value < self.min_value:
            out.append(f"{self.field}: {value} < min {self.min_value}")
        if self.max_value is not None and value > self.max_value:
            out.append(f"{self.field}: {value} > max {self.max_value}")
        if self.pattern is not None and not re.fullmatch(self.pattern, str(value)):
            out.append(f"{self.field}: {value!r} does not match /{self.pattern}/")
        if self.predicate is not None and not self.predicate(value):
            out.append(self.message or f"{self.field}: failed custom predicate")
        return out


@dataclass
class ValidationResult:
    ok: bool
    violations: list[str] = field(default_factory=list)

    def __str__(self) -> str:
        if self.ok:
            return "[PASS] no violations"
        return "[FAIL] " + "; ".join(self.violations)


def validate(record: dict[str, Any], rules: list[Rule]) -> ValidationResult:
    """Apply every rule to a record and collect all violations."""
    violations: list[str] = []
    for rule in rules:
        violations.extend(rule.check(record))
    return ValidationResult(ok=not violations, violations=violations)


def validate_many(
    records: list[dict[str, Any]], rules: list[Rule]
) -> list[ValidationResult]:
    return [validate(r, rules) for r in records]
