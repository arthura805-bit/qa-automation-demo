# qa-automation-demo

A small, runnable Python demonstration of **QA / test-automation** building
blocks: declarative validation rules, a clear violation report, and a pytest
suite with regression examples.

- **declarative rules** — required / type / range / regex / custom-predicate
  checks defined as data (`Rule` dataclass)
- **violation report** — every failing record returns a readable list of reasons
- **regression suite** — a fixed fixture of good and bad records guards behaviour

Standard library at runtime. Synthetic data only. No proprietary code or data.

## Project layout

```
validator.py              # Rule + validate() engine
examples/run_validation.py# run the rules over a sample dataset
tests/test_validator.py   # pytest / standalone tests + regression fixture
requirements.txt          # dev-only: pytest
```

## Run

```bash
python examples/run_validation.py
python -m pytest                  # or: python tests/test_validator.py
```

## Why it matters

QA automation is mostly about making "what counts as correct" explicit and
checkable. Here the rules are plain data, the validator collects *all*
violations (not just the first), and a regression fixture pins expected pass/fail
outcomes so a change in behaviour is caught immediately.

## License

MIT — see [LICENSE](LICENSE).
