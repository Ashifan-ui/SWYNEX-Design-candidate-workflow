# Candidate and Recruiter Workflow — SWYNEX Task 01

## 1. Source-grounded data model

The supplied practice file contains 24 records and these five fields:
- `application_id`
- `role`
- `status`
- `submitted_date`
- `reviewer_role`

The data dictionary describes `application_id` as a synthetic identifier to preserve as text, `submitted_date` as ISO date/time, and the other fields as fictional practice values. The task brief identifies all five as required input fields.

Observed values in the supplied file:
- `role`: `owner`, `agent`, `requester`
- `status`: `pending`, `closed`, `open`
- `reviewer_role`: `recruiter`, `viewer`

The dictionary does not define enumerated allowed values or explain the business meaning of each state. Therefore, the schema does not enforce enums, and the workflow below is explicitly a proposed interpretation for the exercise.

## 2. Actors and permissions

| Actor | Permitted actions | Restricted actions |
|---|---|---|
| Candidate | Submit an application; view own application and its current status | Cannot approve, reject, or directly edit recruiter review status |
| Recruiter | View assigned applications; review; move an application through the proposed review lifecycle | Cannot alter the immutable application identifier |
| Viewer | Read application details | Cannot change application status or application data |

`candidate` is an actor in the workflow, not a value found in `reviewer_role`. The supplied `role` field contains `owner`, `agent`, and `requester`; it is preserved as source data and is not interpreted as an actor permission.

## 3. Proposed application-state workflow

```text
Candidate submits application
            |
            v
         pending
            |
   Recruiter begins review
            |
            v
           open
            |
   Recruiter completes review
            |
            v
          closed
```

Proposed transition permissions:
- Candidate: create a new application in `pending`; read own application.
- Recruiter: `pending -> open`; `open -> closed`.
- Viewer: read-only; no state transitions.
- Candidate and viewer cannot perform recruiter review transitions.

These transitions are design assumptions, not facts established by the CSV. The source contains only a snapshot of statuses and no transition history, timestamps for transitions, or explicit authorization rules. Confirm the proposed lifecycle with the task owner if a different interpretation is intended.

## 4. Field schema

| Field | Type | Required | Rule / source |
|---|---|---:|---|
| `application_id` | String | Yes | Synthetic identifier; preserve as text |
| `role` | String | Yes | Fictional practice value; preserve |
| `status` | String | Yes | Fictional practice value; preserve |
| `submitted_date` | Date / ISO date-time input | Yes | Data dictionary says ISO date/time |
| `reviewer_role` | String | Yes | Fictional reviewer-role value; preserve |

No enum lists are enforced because the data dictionary does not define permitted values. See `schema.js`.

## 5. Data-quality finding

All 24 supplied `submitted_date` values are labels such as `Submitted Date 1`, not ISO date/time strings. They conflict with the data dictionary's stated format. The original values are retained unchanged in `input/practice-data.csv` and `output/working-data.csv`; no dates have been fabricated or silently converted.

## 6. Validation

Three executable validation cases are recorded in `validation-results.csv`:
- T01: a synthetic valid record with all required fields and an ISO date/time.
- T02: a synthetic record with an empty `application_id`.
- T03: a synthetic record with a non-ISO `submitted_date`.

The test fixtures are synthetic and separate from the 24 source rows. See `evidence/test-results.txt` for observed outcomes.

## 7. Limitations and assumptions

- The data is fictional practice data; no real candidate details are present.
- `role` values are not treated as candidate/recruiter account roles.
- The meanings of `pending`, `open`, and `closed` and their transition order are proposed assumptions because no state definitions or history were supplied.
- Authorization rules are proposed design rules; the CSV does not contain user identities or permission records.
- The data dictionary does not define enum constraints for `role`, `status`, or `reviewer_role`.
- The source date values do not satisfy the documented ISO date/time format. The source was not modified.
