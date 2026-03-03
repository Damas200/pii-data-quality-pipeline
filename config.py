# config.py

RAW_FILE = "customers_raw.csv"

OUTPUT_DIR = "outputs"

CLEAN_FILE = f"{OUTPUT_DIR}/customers_cleaned.csv"
MASKED_FILE = f"{OUTPUT_DIR}/customers_masked.csv"

VALIDATION_REPORT = f"{OUTPUT_DIR}/validation_results.txt"
DATA_QUALITY_REPORT = f"{OUTPUT_DIR}/data_quality_report.txt"
PII_REPORT = f"{OUTPUT_DIR}/pii_detection_report.txt"
CLEANING_LOG = f"{OUTPUT_DIR}/cleaning_log.txt"
MASKED_SAMPLE = f"{OUTPUT_DIR}/masked_sample.txt"
EXECUTION_REPORT = f"{OUTPUT_DIR}/pipeline_execution_report.txt"