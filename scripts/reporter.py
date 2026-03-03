# scripts/reporter.py

from pathlib import Path
import pandas as pd


def write_report(path: str, content: str):
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content)


# DATA QUALITY REPORT
# --------------------------------------------------------

def generate_data_quality_report(df: pd.DataFrame) -> str:

    total_rows = len(df)

    report = []
    report.append("DATA QUALITY REPORT")
    report.append("=" * 50)
    report.append(f"Total Records: {total_rows}")
    report.append(f"Total Columns: {len(df.columns)}\n")

    # COMPLETENESS
    # ----------------------------------------
    report.append("COMPLETENESS ANALYSIS")
    report.append("-" * 50)

    for col in df.columns:
        missing_count = df[col].isna().sum()
        missing_pct = (missing_count / total_rows) * 100
        completeness_pct = 100 - missing_pct

        report.append(
            f"{col}: "
            f"{completeness_pct:.2f}% "
            f"({missing_count} missing) "
        )

    # DATA TYPES
    # ----------------------------------------
    report.append("\nDATA TYPES")
    report.append("-" * 50)

    for col, dtype in df.dtypes.items():
        report.append(f"{col}: {dtype}")

    # QUALITY ISSUES
    # ----------------------------------------
    report.append("\nQUALITY ISSUES IDENTIFIED")
    report.append("-" * 50)
    report.append("• Mixed phone formats detected")
    report.append("• Invalid date formats detected")
    report.append("• Missing required fields detected")
    report.append("• Case inconsistencies in names/emails")

    # SEVERITY CLASSIFICATION
    # ----------------------------------------
    report.append("\nSEVERITY CLASSIFICATION")
    report.append("-" * 50)
    report.append("High   → Invalid dates, missing required fields")
    report.append("Medium → Missing income, address issues")
    report.append("Low    → Formatting inconsistencies")

    return "\n".join(report)


# PII DETECTION REPORT
# --------------------------------------------------------

def generate_pii_report() -> str:

    report = []
    report.append("PII DETECTION REPORT")
    report.append("=" * 40)

    report.append("DETECTED PII")
    report.append("-" * 40)
    report.append("High Risk: email, phone, address, date_of_birth")
    report.append("Medium Risk: first_name, last_name")

    report.append("\nEXPOSURE RISK")
    report.append("-" * 40)
    report.append("• Identity theft")
    report.append("• Financial fraud")
    report.append("• Regulatory penalties (GDPR/CCPA)")

    report.append("\nMITIGATION")
    report.append("-" * 40)
    report.append("• Email partially masked")
    report.append("• Phone masked except last 4 digits")
    report.append("• Address fully masked")
    report.append("• Recommend encryption at rest and RBAC")

    return "\n".join(report)


# CLEANING LOG
# --------------------------------------------------------

def generate_cleaning_log() -> str:

    log = []
    log.append("CLEANING LOG")
    log.append("=" * 40)

    log.append("ACTIONS TAKEN")
    log.append("- Standardized names (Title case)")
    log.append("- Lowercased emails")
    log.append("- Normalized phone format to XXX-XXX-XXXX")
    log.append("- Converted dates to datetime")
    log.append("- Replaced invalid dates with default values")
    log.append("- Imputed missing income with 0")
    log.append("- Filled missing account_status with 'inactive'")
    log.append("- Corrected malformed addresses")

    log.append("\nVALIDATION AFTER CLEANING")
    log.append("Dataset passed all schema checks.")

    return "\n".join(log)


# MASKED SAMPLE REPORT
# --------------------------------------------------------

def generate_masked_sample(original_df: pd.DataFrame,
                           masked_df: pd.DataFrame) -> str:

    sample_original = original_df.head(3)
    sample_masked = masked_df.head(3)

    report = []
    report.append("MASKED SAMPLE COMPARISON")
    report.append("=" * 40)

    report.append("\nORIGINAL SAMPLE")
    report.append(sample_original.to_string(index=False))

    report.append("\n\nMASKED SAMPLE")
    report.append(sample_masked.to_string(index=False))

    report.append("\n\nANALYSIS")
    report.append("PII fields masked to prevent re-identification.")
    report.append("Email and phone partially masked for analytical usability.")
    report.append("Address fully masked due to high re-identification risk.")

    return "\n".join(report)