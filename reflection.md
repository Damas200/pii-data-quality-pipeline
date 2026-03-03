# Reflection – PII Detection & Data Quality Validation Pipeline

## Top 5 Data Quality Issues Identified

1. Invalid date formats (mixed formats and invalid strings).
2. Missing or malformed addresses.
3. Non-standard phone formats.
4. Missing account_status values.
5. Case inconsistencies in names and emails.

These issues were detected during initial validation and addressed through structured cleaning rules.

## PII Risk Assessment

The dataset contains high-risk PII including email, phone numbers, physical addresses, and dates of birth.

Potential risks:
- Identity theft
- Financial fraud
- Regulatory penalties (GDPR-like compliance)

Masking ensures sensitive attributes are protected in analytics environments.

## Masking Trade-Offs

Masking preserves partial usability (e.g., email domain, last 4 digits of phone) while protecting identity.

Trade-offs:
- Reduced traceability
- Limited debugging capability
- Slight analytical information loss

Masking is ideal for development and analytics layers but not for operational systems.

## Validator Strengths & Weaknesses

Strengths:
- Declarative schema enforcement
- Clear failure reporting
- Re-validation capability

Weaknesses:
- Does not auto-repair issues
- Schema must evolve with business changes

## Production Considerations

In a real fintech environment:
- Schedule via Airflow
- Add monitoring & alerting
- Encrypt PII at rest
- Implement role-based access control
- Add audit logging

## Lessons Learned

Data validation must occur before and after transformation.
Real-world datasets require defensive cleaning strategies.
Schema enforcement significantly improves downstream reliability.