"""
Main Orchestrator for PII Detection & Data Quality Validation Pipeline
"""

import logging
from datetime import datetime
import pandera as pa

import config

from scripts.loader import load_csv
from scripts.schema import validate_dataframe
from scripts.cleaning import clean_dataframe
from scripts.masker import mask_dataframe
from scripts.reporter import (
    write_report,
    generate_data_quality_report,
    generate_pii_report,
    generate_cleaning_log,
    generate_masked_sample
)


# Logging Configuration
# -------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("outputs/pipeline.log"),
        logging.StreamHandler()
    ],
)

logger = logging.getLogger(__name__)


# Validation Helper
# -------------------------------------------------------

def perform_validation(df, stage: str) -> str:
    try:
        validate_dataframe(df)
        logger.info(f"Validation {stage}: PASS")
        return (
            f"VALIDATION STATUS ({stage}): PASS\n"
            "All checks passed.\n\n"
        )

    except pa.errors.SchemaErrors as e:
        logger.warning(f"Validation {stage}: FAIL")
        output = (
            f"VALIDATION STATUS ({stage}): FAIL\n"
            + "-" * 60 + "\n"
        )
        output += str(e.failure_cases)
        output += "\n\n"
        return output


# Main Execution
# -------------------------------------------------------

def main():

    logger.info("Pipeline execution started.")
    execution_log = []
    execution_log.append("PIPELINE EXECUTION REPORT")
    execution_log.append("=" * 50)
    execution_log.append(f"Execution Time: {datetime.now()}\n")

    # 1️. Load Raw Data
    logger.info("Loading raw dataset.")
    df = load_csv(config.RAW_FILE)
    execution_log.append("✓ Data Loaded")

    # 2️. Data Quality Report
    logger.info("Generating data quality report.")
    dq_report = generate_data_quality_report(df)
    write_report("outputs/data_quality_report.txt", dq_report)
    execution_log.append("✓ Data Quality Report Generated")

    # 3️. PII Detection Report
    logger.info("Generating PII detection report.")
    pii_report = generate_pii_report()
    write_report("outputs/pii_detection_report.txt", pii_report)
    execution_log.append("✓ PII Detection Report Generated")

    # 4️. Validation BEFORE Cleaning
    logger.info("Running validation before cleaning.")
    validation_output = perform_validation(df, "BEFORE CLEANING")
    execution_log.append("✓ Validation Before Cleaning Completed")

    # 5️. Cleaning
    logger.info("Cleaning dataset.")
    cleaned_df = clean_dataframe(df)
    execution_log.append("✓ Data Cleaning Completed")

    # 6️. Cleaning Log
    logger.info("Generating cleaning log.")
    cleaning_log = generate_cleaning_log()
    write_report("outputs/cleaning_log.txt", cleaning_log)
    execution_log.append("✓ Cleaning Log Generated")

    # 7️. Validation AFTER Cleaning
    logger.info("Running validation after cleaning.")
    validation_output += perform_validation(cleaned_df, "AFTER CLEANING")
    write_report(config.VALIDATION_REPORT, validation_output)
    execution_log.append("✓ Validation After Cleaning Completed")

    # 8️. Save Cleaned Dataset
    logger.info("Saving cleaned dataset.")
    cleaned_df.to_csv(config.CLEAN_FILE, index=False)
    execution_log.append("✓ Cleaned Dataset Saved")

    # 9️. Mask PII
    logger.info("Applying PII masking.")
    masked_df = mask_dataframe(cleaned_df)
    masked_df.to_csv(config.MASKED_FILE, index=False)
    execution_log.append("✓ Masked Dataset Saved")

    # . Masked Sample
    logger.info("Generating masked sample report.")
    masked_sample = generate_masked_sample(cleaned_df, masked_df)
    write_report("outputs/masked_sample.txt", masked_sample)
    execution_log.append("✓ Masked Sample Report Generated")

    # Final Status
    execution_log.append("\nFINAL STATUS: SUCCESS")
    write_report(config.EXECUTION_REPORT, "\n".join(execution_log))

    logger.info("Pipeline execution completed successfully.")


if __name__ == "__main__":
    main()