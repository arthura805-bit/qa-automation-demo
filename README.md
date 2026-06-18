# qa-automation-demo

QA / test-automation building blocks in Python — declarative validation rules, a
clear violation report, and a pytest regression suite.

## What this demonstrates
- **Declarative rules** — required / type / range / regex / custom-predicate
  checks defined as data (`Rule` dataclass).
- **Violation report** — every failing record returns a readable list of reasons
  (all violations, not just the first).
- **Regression suite** — a fixed fixture of good and bad records pins expected
  pass/fail outcomes so behaviour changes are caught immediately.

## Run
```bash
python examples/run_validation.py
```

## Run tests
```bash
python -m pytest                 # if pytest is installed
python tests/test_validator.py   # standalone, no dependencies
```

## How it works
Rules are plain data; `validate(record, rules)` applies every rule and collects
all violations into a `ValidationResult`. Because the rules are declarative, the
same engine validates any record shape.

## Scope
A focused demonstration of QA-automation discipline — declarative validation,
complete violation reporting and regression pinning. Standard library at runtime,
synthetic data only. Not a product, not a benchmark.

## License
MIT — see [LICENSE](LICENSE).
