# STATUS

## What was built

A local-first Python CLI for logging blood pressure readings, built for
Asdale Dynamics, LLC as education-only health admin software (not medical
advice).

Files:
- `bp_log.py` — CLI module: add, list, summary, categories commands
- `conftest.py` — pytest path setup
- `tests/test_bp_log.py` — 11 automated tests
- `README.md` — beginner-friendly usage instructions with copy-paste commands, example output, and Asdale Dynamics, LLC credit
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — problem framing with VERDICT: BUILD
- `.gitignore` — excludes pycache and storage data
- `STATUS.md` — this file

## How to run it

```
python3 bp_log.py add --systolic 120 --diastolic 80 --pulse 72 --notes "morning"
python3 bp_log.py list
python3 bp_log.py summary
python3 bp_log.py categories
```

Use `--storage <path>` to log to a different JSON file. Default storage is
`~/.bp_log/readings.json`. No account, no network, no cloud sync.

## Verification results

- `python3 -m pytest -q`: 11 passed
- CLI commands exercised end to end: add, list, summary, categories all run
  and print the "Education only. Not medical advice." disclaimer
- LICENSE copyright line is exactly: Copyright (c) 2026 Asdale Dynamics, LLC
- README.md credits Asdale Dynamics, LLC
- README.md contains a Usage section with copy-paste commands and example output
- No stubs, TODOs, placeholder content, secrets, API keys, or personal data
- No `.github/workflows` files
- Git initialized and committed locally (3 commits); never pushed

## Known gaps

- Category thresholds are general beginner-education guidance (AHA-style);
  they are not medical advice and should not replace clinician guidance.
- Storage is a single local JSON file; no sync, export, or multi-user support.
- Pulse and notes are optional fields.
