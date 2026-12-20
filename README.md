# Repository Workflow - Task 01 (DevOps Internship, Swynex Technologies)

> ALL DATA IS SYNTHETIC - fictional practice case. No real records, no credentials.

## Purpose
Demonstrate a **branch workflow** and a **protected release path** for a
simulated delivery pipeline.

## Inputs
| File | Role |
|---|---|
| practice-data.csv | 24 records, 5 fields (original input, unchanged) |
| data-dictionary.csv | Field meanings/units |
| mock-input.json | Working copy (JSON, same 24 records) |
| validation-template.csv | Filled test log |

## Tools
- Git (branching, tags, protection rules)
- Python 3 (validator; PowerShell fallback included)
- Mermaid / draw.io for the workflow diagram

## Branch workflow
- `main` - PROTECTED; release only, no direct push
- `develop` - integration branch
- `feature/<name>` - short-lived work branches
- `release/<version>` - cut from develop, merged to main via PR

**Protected release path:** `feature -> develop -> release -> main`

## Assumptions
- status in {open, pending, closed}; stage in {received, processing, shipped, complete}.
- duration_seconds is a non-negative integer; run_id is unique text.
- Empty/missing values are flagged, never silently replaced.

## Limitations
- Single-repo sandbox; protection rules documented (local, not server-enforced).
- No real CI runner; validation is a local script.

## Reproducibility
    python validate.py --input mock-input.json --output working-data.json
    # See validation-log.txt for observed output.