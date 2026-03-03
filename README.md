# PII Detection & Data Quality Validation Pipeline

## Overview

This project implements a modular, production-style data quality and PII governance pipeline for a fintech customer dataset.

The pipeline:

- Profiles incoming raw data
- Detects Personally Identifiable Information (PII)
- Enforces a strict data contract (schema validation)
- Remediates quality issues
- Re-validates cleaned data
- Applies masking strategies
- Generates reports

---

## Architecture

```

                    customers_raw.csv
                              │
                              ▼
                     Data Profiling Layer
                              │
                              ├──────────────► data_quality_report.txt
                              │
                              ▼
                     PII Detection Layer
                              │
                              ├──────────────► pii_detection_report.txt
                              │
                              ▼
                   Schema Validation (Raw)
                              │
                              ├──────────────► validation_results.txt (BEFORE)
                              │
                              ▼
                        Data Cleaning
                              │
                              ├──────────────► cleaning_log.txt
                              │
                              ▼
                   Schema Re-Validation
                              │
                              ├──────────────► validation_results.txt (AFTER)
                              │
                              ▼
                         PII Masking
                              │
                              ├──────────────► masked_sample.txt
                              │
                              ▼
        customers_cleaned.csv        customers_masked.csv
                              │
                              ▼
                   pipeline_execution_report.txt

```

---

## Technology Stack

- Python 3.12
- pandas
- pandera (strict schema validation)
- logging (observability)
- Modular package structure

---

## Project Structure

```text

scripts/
loader.py        → Data ingestion
schema.py        → Data contract enforcement
cleaning.py      → Transformation & remediation
masker.py        → PII masking logic
reporter.py      → Automated reporting

main.py              → Orchestrator
config.py            → Centralized paths
outputs/             → Generated artifacts

```

---

## Data Contract Enforcement

The schema enforces:

- Unique & positive `customer_id`
- Alphabetic name constraints
- Valid email format
- Normalized phone format (XXX-XXX-XXXX)
- Valid datetime fields
- Address length bounds
- Income range validation
- Restricted account status values

Raw data must fail validation.
Cleaned data must pass validation.

This ensures deterministic data integrity.

---

## Data Quality Controls

The pipeline evaluates:

- Completeness (% missing per column)
- Data types
- Invalid formats
- Business rule violations

Severity classification is included in reporting.

---

## PII Governance Strategy

Detected PII fields are classified by risk:

High Risk:
- Email
- Phone
- Address
- Date of birth

Medium Risk:
- First name
- Last name

Mitigation:
- Partial masking for analytical usability
- Full masking for high re-identification risk
- Recommendation for encryption at rest and RBAC

---

## Observability

The pipeline includes:

- Structured logging (pipeline.log)
- Before/after validation reporting
- Cleaning audit trail
- Execution report with lifecycle trace

This supports traceability and compliance audits.

---

## How to Run

```bash
pip install -r requirements.txt
python main.py
````

Outputs are generated inside `/outputs`.

---

## Why This Matters

In regulated environments, pipelines must:

* Enforce schema contracts
* Prevent silent data corruption
* Protect sensitive information
* Provide audit evidence
* Be reproducible

This project demonstrates those principles.

---

## Future Improvements

* Airflow orchestration
* Data quality monitoring thresholds
* Alerting on validation failures
* Encryption-at-rest integration
* Unit testing layer
* Containerization (Docker)

---

Author: Damas Niyonkuru
