
from pathlib import Path
import pandas as pd
from datetime import datetime

# ---------------------------------
# 1. File paths and configuration
# ---------------------------------

ROOT = Path(__file__).resolve().parent

INPUT = ROOT / "input" / "practice-data.csv"
OUT = ROOT / "output" / "validation-results.csv"
LOG = ROOT / "evidence" / "test-results.txt"

REQUIRED = [
    "application_id",
    "role",
    "status",
    "submitted_date",
    "reviewer_role"
]


# ---------------------------------
# 2. ISO date/time validation
# ---------------------------------

def iso_datetime(value):
    try:
        datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )
        return True

    except (ValueError, AttributeError):
        return False


# ---------------------------------
# 3. Main record validation
# ---------------------------------

def validate_record(record, existing_ids=None):

    errors = []

    if existing_ids is None:
        existing_ids = set()

    # Check required fields
    for field in REQUIRED:

        value = str(record.get(field, "")).strip()

        if not value:
            errors.append(f"{field} is required")

    # Check date format
    submitted_date = str(
        record.get("submitted_date", "")
    ).strip()

    if submitted_date:

        if not iso_datetime(submitted_date):
            errors.append(
                "submitted_date must be ISO date/time"
            )

    # Check duplicate application ID
    application_id = str(
        record.get("application_id", "")
    ).strip()

    if application_id and application_id in existing_ids:
        errors.append(
            "application_id must be unique"
        )

    return errors


# ---------------------------------
# 4. Read source CSV
# ---------------------------------

source = pd.read_csv(
    INPUT,
    dtype=str,
    keep_default_na=False
)

# Check required columns exist
missing_columns = [
    field for field in REQUIRED
    if field not in source.columns
]

if missing_columns:
    raise ValueError(
        f"Missing CSV columns: {missing_columns}"
    )


# ---------------------------------
# 5. Synthetic test records
# ---------------------------------

valid = {
    "application_id": "APPLICATION-TEST-0001",
    "role": "owner",
    "status": "pending",
    "submitted_date": "2026-12-17T10:30:00",
    "reviewer_role": "recruiter"
}

missing = valid.copy()
missing["application_id"] = ""

bad_date = valid.copy()
bad_date["submitted_date"] = "Submitted Date 1"

duplicate = valid.copy()


# ---------------------------------
# 6. Define test cases
# ---------------------------------

cases = [
    (
        "T01",
        "Normal input",
        valid,
        set(),
        True,
        "Accept a valid record."
    ),

    (
        "T02",
        "Missing or empty input",
        missing,
        set(),
        False,
        "Reject a record with a missing required field."
    ),

    (
        "T03",
        "Constraint violation",
        bad_date,
        set(),
        False,
        "Reject a record with a non-ISO date."
    ),

    (
        "T04",
        "Duplicate application ID",
        duplicate,
        {"APPLICATION-TEST-0001"},
        False,
        "Reject a duplicate application_id."
    )
]


# ---------------------------------
# 7. Execute tests
# ---------------------------------

rows = []

log = [
    "SWYNEX TASK 01 - VALIDATION EXECUTION LOG",
    "=" * 45,
    f"Source rows: {len(source)}"
]

iso_valid_count = sum(
    iso_datetime(value)
    for value in source["submitted_date"]
)

log.append(
    f"Source ISO-valid dates: {iso_valid_count}/{len(source)}"
)

for tid, name, fixture, existing_ids, expected_valid, description in cases:

    # Run actual validation
    errors = validate_record(
        fixture,
        existing_ids
    )

    # Determine actual result
    actual_valid = len(errors) == 0

    observed = (
        "Accepted"
        if actual_valid
        else "Rejected: " + "; ".join(errors)
    )

    # Compare actual result with expected result
    passed = actual_valid == expected_valid

    result = "PASS" if passed else "FAIL"

    evidence = (
        f"Test {tid}; errors={errors}"
    )

    rows.append({
        "test_id": tid,
        "test_case": name,
        "expected": description,
        "observed": observed,
        "pass_fail": result,
        "evidence": evidence
    })

    log.extend([
        "",
        f"{tid} - {name}",
        f"Expected: {description}",
        f"Observed: {observed}",
        f"Errors: {errors}",
        f"Result: {result}"
    ])


# ---------------------------------
# 8. Validate original source data
# ---------------------------------

source_errors = []

seen_ids = set()

for index, record in source.iterrows():

    errors = validate_record(
        record.to_dict(),
        seen_ids
    )

    application_id = record["application_id"].strip()

    if application_id:
        seen_ids.add(application_id)

    if errors:
        source_errors.append(
            f"Row {index + 1}: {errors}"
        )

log.extend([
    "",
    "SOURCE DATA VALIDATION",
    "=" * 30,
    f"Total rows: {len(source)}",
    f"Rows with validation errors: {len(source_errors)}"
])

for error in source_errors:
    log.append(error)


# ---------------------------------
# 9. Save validation results
# ---------------------------------

OUT.parent.mkdir(parents=True, exist_ok=True)
LOG.parent.mkdir(parents=True, exist_ok=True)

results_df = pd.DataFrame(rows)

results_df.to_csv(
    OUT,
    index=False
)

LOG.write_text(
    "\n".join(log),
    encoding="utf-8"
)


# ---------------------------------
# 10. Display summary
# ---------------------------------

passed_count = sum(
    row["pass_fail"] == "PASS"
    for row in rows
)

failed_count = len(rows) - passed_count

print("\nVALIDATION COMPLETED")
print("--------------------")

print(f"Total tests: {len(rows)}")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")

print(f"\nResults saved: {OUT}")
print(f"Evidence saved: {LOG}")
