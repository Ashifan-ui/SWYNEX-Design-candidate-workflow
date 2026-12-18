
# SWYNEX Full Stack Development Internship — Task 01

## Deliverables

- `output/workflow.md` — Proposed candidate/recruiter workflow, states, permissions, schema notes, assumptions and limitations.
- `schema.js` — Mongoose schema for the five required input fields.
- `output/working-data.csv` — Separate working copy; original values preserved.
- `output/validation-results.csv` — Results from four synthetic validation tests.
- `evidence/test-results.txt` — Execution log with expected and observed results.
- `input/` — Copies of the three supplied CSV files.
- `input/validation-template-completed.csv` — Completed copy of the supplied validation template.

## Tools

- Python 3
- pandas for CSV reading and writing
- Node.js / Mongoose for schema definition

No live database connection is configured.

## Reproduce the validation

From the project root directory, run:

```bash
python validate.py
```

The script runs four synthetic validation tests and refreshes:

- `output/validation-results.csv`
- `evidence/test-results.txt`

## Setup

1. Install Python 3.
2. Install pandas:

```bash
python -m pip install pandas
```

3. Keep the supplied CSV files in the `input/` directory.
4. Run:

```bash
python validate.py
```

## Validation Cases

- T01 — Normal input: accepts a valid record.
- T02 — Missing input: rejects a record with an empty required field.
- T03 — Invalid date: rejects a non-ISO submitted_date.
- T04 — Duplicate application ID: rejects an ID already present in the supplied existing-ID set.

## Key Finding

The data dictionary specifies `submitted_date` as ISO date/time, but all 24 source values are labels such as `Submitted Date 1`.

The original source files are preserved unchanged. The date-format mismatch is reported rather than silently repaired.

## Assumptions

- All five named fields are required, following the task brief.
- `application_id` is treated as a unique identifier.
- No enum lists are enforced because the data dictionary does not define allowed values.
- The application-state sequence `pending -> open -> closed` and actor permissions are proposed design assumptions, not facts proven by the input CSV.
- `role` is preserved as a fictional application field and is not treated as the candidate/recruiter actor identity.

## Limitations

- The supplied files do not define detailed state semantics, transition history, account records, or a formal authorization matrix.
- The Mongoose schema is supplied as source code; no live database was configured or connected.
- Python validation covers four synthetic test fixtures. It also reports validation errors found in the original source records.
- The Python validation script does not execute the Mongoose schema itself.
