# SWYNEX Task 01 — Define Interfaces

A small Python implementation and documentation package for the **simulated sensor monitor** assignment.

## Deliverables
- `docs/interface-spec.md` — virtual sensor interface and proposed units.
- `docs/assumptions.md` — explicit design assumptions and decisions.
- `src/sensor_interface.py` — input validation and CSV output.
- `data/original/` — copies of the supplied source files, preserved as received.
- `data/working/practice-input.csv` — separate working copy of supplied practice data.
- `data/working/validated-output.csv` — output created after successful validation.
- `evidence/validation-results.csv` and `evidence/test-log.txt` — three validation cases and execution evidence.

## Tools
- Python 3 (standard library only; no third-party packages required).
- CSV and JSON are used as the supplied interchange formats.

## Run
From this project directory:

```bash
python src/sensor_interface.py data/working/practice-input.csv data/working/validated-output.csv
python -m unittest discover -s tests -v
```

## Validation cases
1. Normal input: the supplied 24-row practice dataset should validate and produce a 24-row output.
2. Empty input: an empty record collection should be rejected with `input contains no records`.
3. Constraint violation: a synthetic record using unsupported sensor `humidity` should be rejected.

See `evidence/validation-results.csv` for expected and observed results. Evidence records only checks actually executed in this package.

## Workflow
1. Supplied files are copied to `data/original/`.
2. The practice CSV is copied to `data/working/practice-input.csv`.
3. The validator checks required fields, timestamp format/timezone, sensor key, finite numeric values, and status label.
4. If all records pass, it writes the six original interface fields to `validated-output.csv`.
5. Test results and evidence are stored separately.

## Assumptions and limitations
- The dataset is fictional practice data.
- The supplied dictionary does not assign physical units. V, A, and °C are proposed interface assumptions only; they are not confirmed source metadata.
- No hardware, calibration, sample rate, communication protocol, or alarm behavior is specified.
- The implementation does not modify missing values, change status labels, or infer alarms.
- Unsupported sensor/status labels are rejected rather than silently accepted.
