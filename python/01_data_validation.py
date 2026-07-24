import numpy as np
import pandas as pd
from pathlib import Path

STATUS_PASS = "PASS"
STATUS_WARNING = "WARNING"
STATUS_FAIL = "FAIL"

class ValidationReport:
    """
    Handles both console output and report generation.
    """

    def __init__(self):
        self.lines = []
        self.pass_count = 0
        self.fail_count = 0
        self.warning_count = 0

    def log(self, message = ""):
        print(message)
        self.lines.append(message)

    def save(self, output_path):
        with open(output_path , "w", encoding="utf-8") as file:
            file.write("\n".join(self.lines))

# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = (
    PROJECT_ROOT 
    / "data"
    / "raw"
    / "tech_advertising_campaigns_dataset.csv"
)

PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed"

REPORT_PATH = PROCESSED_DATA_PATH / "validation_report.txt" 


# ==========================================
# LOAD DATASET
# ==========================================


def load_dataset(file_path: Path, report : ValidationReport) -> pd.DataFrame:
    """
    Load the raw advertising dataset.

    Parameters
    ----------
    file_path : Path
        Path to the CSV dataset.

    Returns
    -------
    pd.DataFrame
        Loaded dataset.
    """

    try:
        df = pd.read_csv(file_path)

        report.log("=" * 60)
        report.log("DATASET LOADED SUCCESSFULLY:")
        report.log("=" * 60)
        report.log(f"File  : {file_path.name}")
        report.log(f"Rows  : {len(df):,}")
        report.log(f"Columns : {len(df.columns)}")
        report.log()

        return df
    
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found:\n{file_path}"
        )
    except Exception as e:
        raise Exception(
            f"Unable to load dataset .\n{e}"
        )

# ==========================================
# DATASET OVERVIEW
# ==========================================

def dataset_overview(df : pd.DataFrame, report : ValidationReport) -> None:

    """
    Display high-level information about the dataset.
    """

    memory_usage = df.memory_usage(deep=True).sum() / (1024 ** 2)

    report.log("=" * 60)
    report.log("DATASET OVERVIEW")
    report.log("=" * 60)

    report.log(f"Rows  : {df.shape[0]:,}")
    report.log(f"Columns : {df.shape[1]}")
    report.log(f"Memory Usage : {memory_usage:.2f} MB")

    report.log("DataTypes")
    report.log("-" * 30)

    for dtype, count in (
    df.dtypes.value_counts()
    .sort_values(ascending=False)
    .items()
):
        report.log(f"{str(dtype):<15}: {count}")
    report.log()


# ==========================================
# MISSING VALUE ANALYSIS
# ==========================================

def check_missing_values(
    df: pd.DataFrame,
    report: ValidationReport
) -> None:
    
    """
    Analyze missing values in the dataset.
    """

    report.log("=" * 60)
    report.log("MISSING VALUE ANALYSIS")
    report.log("=" * 60)

    missing_count = df.isna().sum()
    missing_percentage = (missing_count / len(df)) * 100

    missing_summary = pd.DataFrame({
        "Missing Values": missing_count,
        "Percentage (%)": missing_percentage
    })

    # Keep only columns that have missing values
    missing_summary = missing_summary[
        missing_summary["Missing Values"] > 0
    ].sort_values(
        by="Missing Values",
        ascending=False
    )

    if missing_summary.empty:
        report.log("No missing values detected.")
        report.log()
        report.log(STATUS_PASS)
    else:
        report.log(
            missing_summary.to_string(
                float_format=lambda x: f"{x:.2f}"
            )
        )
        report.log()
        report.log(STATUS_WARNING)

    report.log()

def check_duplicates(df : pd.DataFrame, report : ValidationReport) -> None:
    """
    Analyze duplicate records in the dataset.
    """

    report.log("=" * 60)
    report.log("DUPLICATE ANALYSIS")
    report.log("=" * 60)

    duplicate_count = df.duplicated().sum()
    
    duplicate_percentage = (duplicate_count / len(df)) * 100

    report.log(
    f"{'Duplicate Rows':<20}: {duplicate_count} ({duplicate_percentage:.2f}%)"
)

    if duplicate_count == 0:
        report.log()
        report.log(STATUS_PASS)
    else:
        report.log()
        report.log(STATUS_WARNING)
        report.log(f"Action Required : Remove {duplicate_count} duplicate rows.")

    report.log()

# ==========================================
# BUSINESS RULE VALIDATION
# ==========================================


def log_rule_result(
    report: ValidationReport,
    rule_name: str,
    status: str,
    details: list[str] | None = None
) -> None:

    if status == STATUS_PASS:
        report.pass_count += 1

    elif status == STATUS_WARNING:
        report.warning_count += 1

    elif status == STATUS_FAIL:
        report.fail_count += 1

    report.log(f"Rule   : {rule_name}")
    report.log(f"Status : {status}")

    if details:
        report.log("Details:")
        for line in details:
            report.log(f"  • {line}")

    report.log()


# ==========================================
# BUSINESS RULE CONFIGURATION
# ==========================================

NON_NEGATIVE_METRICS = [
    ("ad_spend", "Ad Spend"),
    ("revenue", "Revenue"),
    ("CPC", "Cost Per Click (CPC)"),
    ("CPA", "Cost Per Acquisition (CPA)"),
    ("ROAS", "Return On Ad Spend (ROAS)")
]

PERCENTAGE_METRICS = [
    ("CTR", "Click Through Rate (CTR)"),
    ("conversion_rate", "Conversion Rate"),
    ("bounce_rate", "Bounce Rate")
]

FORMULA_VALIDATIONS = [
    {
        "column": "CTR",
        "display_name": "Click Through Rate (CTR)",
        "numerator": "clicks",
        "denominator": "impressions",
        "multiplier": 100
    },
    {
        "column": "conversion_rate",
        "display_name": "Conversion Rate",
        "numerator": "conversions",
        "denominator": "clicks",
        "multiplier": 100
    },
    {
        "column": "CPC",
        "display_name": "Cost Per Click (CPC)",
        "numerator": "ad_spend",
        "denominator": "clicks",
        "multiplier": 1
    },
    {
        "column": "CPA",
        "display_name": "Cost Per Acquisition (CPA)",
        "numerator": "ad_spend",
        "denominator": "conversions",
        "multiplier": 1
    },
    {
        "column": "ROAS",
        "display_name": "Return On Ad Spend (ROAS)",
        "numerator": "revenue",
        "denominator": "ad_spend",
        "multiplier": 1
    }
]

def check_business_rules(
    df: pd.DataFrame,
    report: ValidationReport
) -> None:
    """
    Validate business rules for the advertising dataset.
    """

    report.log("=" * 60)
    report.log("BUSINESS RULE VALIDATION")
    report.log("=" * 60)

    validate_campaign_id(df, report)
    validate_clicks_vs_impressions(df, report)
    validate_conversions_vs_clicks(df, report)
    for column, display_name in NON_NEGATIVE_METRICS:
        validate_non_negative_metric(
        df,
        report,
        column,
        display_name
    )
    for column, display_name in PERCENTAGE_METRICS:
        validate_percentage_metric(
        df,
        report,
        column,
        display_name
    )

    for config in FORMULA_VALIDATIONS:
        validate_formula_metric(
        df,
        report,
        config
    )

    validate_profit_formula(
    df,
    report
)
    report.log()


def validate_campaign_id(
    df: pd.DataFrame,
    report: ValidationReport
) -> None:
    """
    Validate that campaign IDs are unique.
    """

    duplicate_campaigns = df["campaign_id"].duplicated().sum()

    if duplicate_campaigns == 0:
        log_rule_result(
        report,
        "Campaign IDs must be unique",
        STATUS_PASS
    )
    else:
        log_rule_result(
        report,
        "Campaign IDs must be unique",
        STATUS_FAIL,
        [
        f"{duplicate_campaigns} duplicate campaign IDs found."
        ]
    )

def validate_clicks_vs_impressions(df : pd.DataFrame, report : ValidationReport) -> None :

    """
    Validate that clicks never exceed impressions.
    """

    violations = df[df["clicks"] > df["impressions"]]

    violation_count = len(violations)

    if violation_count == 0:
        log_rule_result(
            report,
            "Clicks must not exceed impressions.",
            STATUS_PASS,
        )

    else:
        log_rule_result(
            report,
            "Clicks must not exceed impressions.",
            STATUS_FAIL,
            [
            f"{violation_count} records violate this rule."
            ]
        )

def validate_conversions_vs_clicks(df : pd.DataFrame, report : ValidationReport) -> None :
        
    """
    Validate that conversions never exceed clicks.
    """

    violations = df[df["conversions"] > df["clicks"]]
    
    violation_count = len(violations)
    
    if violation_count == 0:
            log_rule_result(
                report,
                "Conversions must not exceed clicks.",
                STATUS_PASS,
            )
    
    else:
            log_rule_result(
                report,
                "Conversions must not exceed clicks.",
                STATUS_FAIL,
                [
                f"{violation_count} records violate this rule."
                ]
            )

def validate_non_negative_metric(
    df: pd.DataFrame,
    report: ValidationReport,
    column: str,
    display_name: str
) -> None:
    """
    Validate that a numeric metric does not contain negative values.
    """

    violations = df[df[column] < 0]

    violation_count = len(violations)

    if violation_count == 0:
        log_rule_result(
            report,
            f"{display_name} must be non-negative",
            STATUS_PASS
        )

    else:
        log_rule_result(
            report,
            f"{display_name} must be non-negative",
            STATUS_FAIL,
            [
                f"{violation_count} records contain negative values."
            ]
        )

def validate_percentage_metric( df: pd.DataFrame,
    report: ValidationReport,
    column: str,
    display_name: str) -> None:

    """
    Validate that percentage metrics strictly lie between 0 and 100.
    """

    violations = df[
        (df[column] < 0) |
        (df[column] > 100)
    ]

    violation_count = len(violations)

    if violation_count == 0:

        log_rule_result(
            report,
            f"{display_name} must be between 0 and 100",
            STATUS_PASS
        )

    else:

        log_rule_result(
            report,
            f"{display_name} must be between 0 and 100",
            STATUS_FAIL,
            [
                f"{violation_count} records contain invalid percentage values."
            ]
        )

def validate_calculated_metric(
    report: ValidationReport,
    rule_name: str,
    expected: pd.Series,
    actual: pd.Series,
    tolerance: float = 0.01
) -> None:

    """
    Compare calculated metric values with stored values.
    """

    differences = (expected - actual).abs()

    violations = differences > tolerance

    violation_count = violations.sum()

    if violation_count == 0:

        log_rule_result(
            report,
            rule_name,
            STATUS_PASS
        )

    else:

        log_rule_result(
            report,
            rule_name,
            STATUS_FAIL,
            [
        f"{violation_count} records have incorrect calculated values.",
        f"Maximum absolute difference: {differences.max():.4f}"
            ]
        )

        
def validate_formula_metric(
    df: pd.DataFrame,
    report: ValidationReport,
    config: dict
) -> None:
    """
    Validate a calculated metric using a numerator and denominator.
    """
    column = config["column"]
    display_name = config["display_name"]
    numerator = config["numerator"]
    denominator = config["denominator"]
    multiplier = config["multiplier"]

    expected = pd.Series(
    np.where(
        df[denominator] == 0,
        0.0,
        (df[numerator] / df[denominator]) * multiplier
    ),
    index=df.index
    )

    validate_calculated_metric(
    report,
    f"{display_name} formula validation",
    expected,
    df[column]
)

def validate_profit_formula(
    df: pd.DataFrame,
    report: ValidationReport
) -> None:

    expected = df["revenue"] - df["ad_spend"]

    validate_calculated_metric(
        report,
        "Profit formula validation",
        expected,
        df["profit"]
    )

def validation_summary(report: ValidationReport) -> None:
    """
    Display validation summary.
    """

    report.log("=" * 60)
    report.log("VALIDATION SUMMARY")
    report.log("=" * 60)

    report.log(f"{'PASS':<10}: {report.pass_count}")
    report.log(f"{'WARNING':<10}: {report.warning_count}")
    report.log(f"{'FAIL':<10}: {report.fail_count}")

    if report.fail_count > 0:
        overall_status = STATUS_FAIL
    elif report.warning_count > 0:
        overall_status = STATUS_WARNING
    else:
        overall_status = STATUS_PASS

    report.log()
    report.log(f"Overall Status : {overall_status}")
    report.log("\nDataset passed all validation checks.")
    report.log()





# ==========================================
# MAIN
# ==========================================

def main():
    report = ValidationReport()
    df = load_dataset(RAW_DATA_PATH,report)
    dataset_overview(df,report)
    check_missing_values(df, report)
    check_duplicates(df, report)
    check_business_rules(df, report)
    validation_summary(report)
    report.save(REPORT_PATH)


if __name__ == "__main__":
    main()