import pandas as pd
import numpy as np
from pathlib import Path


# ==========================================
# FEATURE ENGINEERING REPORT
# ==========================================

class FeatureEngineeringReport:
    """
    Generate and save the feature engineering report.

    This class collects log messages generated during the
    feature engineering pipeline and writes them to a
    structured text report for documentation and auditing.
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

PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed"

CLEANED_DATA_PATH = (
    PROCESSED_DATA_PATH
    / "cleaned_tech_advertising_campaigns.csv"
)

FEATURE_ENGINEERED_DATA_PATH = (
    PROCESSED_DATA_PATH
    / "featured_tech_advertising_campaigns.csv"
)

REPORT_PATH = (
    PROCESSED_DATA_PATH
    / "feature_engineering_report.txt"
) 


# ==========================================
# LOAD DATASET
# ==========================================


def load_dataset(file_path: Path, report : FeatureEngineeringReport) -> pd.DataFrame:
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
# PROFIT MARGIN
# ==========================================

def calculate_profit_margin_percentage(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Calculate the profit margin for each campaign.

    Formula:
        Profit Margin (%) = (Profit / Revenue) × 100
    """

    report.log("=" * 60)
    report.log("PROFIT MARGIN")
    report.log("=" * 60)

    df["profit_margin_percentage"] = np.where(
        df["revenue"] > 0,
        ((df["profit"] / df["revenue"]) * 100).round(2),
        0.00
    )

    report.log("Profit margin calculated successfully.")
    report.log()

    return df

# ==========================================
# ROAS CATEGORY
# ==========================================

def categorize_roas(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaigns based on Return on Ad Spend (ROAS).
    """

    report.log("=" * 60)
    report.log("ROAS CATEGORY")
    report.log("=" * 60)

    conditions = [
    df["ROAS"] < 1,
    (df["ROAS"] >= 1) & (df["ROAS"] < 5),
    df["ROAS"] >= 5
]

    categories = [
        "Poor",
        "Average",
        "Excellent"
    ]

    df["roas_category"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("ROAS categories created successfully.")
    report.log()

    return df

# ==========================================
# CTR CATEGORY
# ==========================================

def categorize_ctr(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaigns based on Click-Through Rate (CTR).
    """

    report.log("=" * 60)
    report.log("CTR CATEGORY")
    report.log("=" * 60)

    conditions = [
    df["CTR"] < 1,
    (df["CTR"] >= 1) & (df["CTR"] < 3),
    df["CTR"] >= 3
]

    categories = [
        "Low",
        "Medium",
        "High"
    ]

    df["ctr_category"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("CTR categories created successfully.")
    report.log()

    return df


# ==========================================
# QUALITY SCORE CATEGORY
# ==========================================

def categorize_quality_score(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaigns based on quality score.
    """

    report.log("=" * 60)
    report.log("QUALITY SCORE CATEGORY")
    report.log("=" * 60)

    conditions = [
        df["quality_score"] <= 3,
        (df["quality_score"] >= 4) & (df["quality_score"] <= 7),
        df["quality_score"] >= 8
    ]

    categories = [
        "Low",
        "Medium",
        "High"
    ]

    df["quality_score_category"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("Quality score categories created successfully.")
    report.log()

    return df


# ==========================================
# TIME SLOT
# ==========================================

def create_time_slot(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaigns based on hour of the day.
    """

    report.log("=" * 60)
    report.log("TIME SLOT")
    report.log("=" * 60)

    conditions = [
        df["hour_of_day"].between(0, 5),
        df["hour_of_day"].between(6, 11),
        df["hour_of_day"].between(12, 16),
        df["hour_of_day"].between(17, 20),
        df["hour_of_day"].between(21, 23)
    ]

    categories = [
        "Late Night",
        "Morning",
        "Afternoon",
        "Evening",
        "Night"
    ]

    df["time_slot"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("Time slot feature created successfully.")
    report.log()

    return df


# ==========================================
# ENGAGEMENT CATEGORY
# ==========================================

def categorize_engagement(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaign engagement based on pages per session.
    """

    report.log("=" * 60)
    report.log("ENGAGEMENT CATEGORY")
    report.log("=" * 60)

    conditions = [
        df["pages_per_session"] < 2,
        (df["pages_per_session"] >= 2) &
        (df["pages_per_session"] < 4),
        df["pages_per_session"] >= 4
    ]

    categories = [
        "Low",
        "Medium",
        "High"
    ]

    df["engagement_category"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("Engagement categories created successfully.")
    report.log()

    return df


# ==========================================
# CAMPAIGN STAGE
# ==========================================

def create_campaign_stage(
    df: pd.DataFrame,
    report: FeatureEngineeringReport
) -> pd.DataFrame:
    """
    Categorize campaigns based on campaign duration.
    """

    report.log("=" * 60)
    report.log("CAMPAIGN STAGE")
    report.log("=" * 60)

    conditions = [
        df["campaign_day"] <= 10,
        (df["campaign_day"] > 10) &
        (df["campaign_day"] <= 20),
        df["campaign_day"] > 20
    ]

    categories = [
        "Early",
        "Mid",
        "Mature"
    ]

    df["campaign_stage"] = np.select(
        conditions,
        categories,
        default="Unknown"
    )

    report.log("Campaign stage feature created successfully.")
    report.log()

    return df


# ==========================================
# SAVE FEATURE ENGINEERED DATASET
# ==========================================

def save_feature_engineered_dataset(
    df: pd.DataFrame,
    output_path: Path,
    report: FeatureEngineeringReport
):
    """
    Save the feature engineered dataset.
    """

    report.log("=" * 60)
    report.log("SAVING FEATURE ENGINEERED DATASET")
    report.log("=" * 60)

    df.to_csv(
        output_path,
        index=False
    )

    report.log(f"Dataset saved successfully to: {output_path}")
    report.log(f"Total Rows    : {len(df):,}")
    report.log(f"Total Columns : {len(df.columns)}")
    report.log()

    return df


# ==========================================
# FEATURE ENGINEERING SUMMARY
# ==========================================

def feature_engineering_summary(
    report: FeatureEngineeringReport
):
    """
    Display feature engineering summary.
    """

    report.log("=" * 60)
    report.log("FEATURE ENGINEERING SUMMARY")
    report.log("=" * 60)

    report.log("New Features Created:")
    report.log("1. profit_margin_percentage")
    report.log("2. roas_category")
    report.log("3. ctr_category")
    report.log("4. quality_score_category")
    report.log("5. time_slot")
    report.log("6. engagement_category")
    report.log("7. campaign_stage")
    report.log()

    report.log("Feature engineering completed successfully.")
    report.log("=" * 60)
    report.log()


# ==========================================
# MAIN
# ==========================================

def main():
    """
    Execute the complete feature engineering pipeline.
    """
    report = FeatureEngineeringReport()

    df = load_dataset(
        CLEANED_DATA_PATH,
        report
    )

    df = calculate_profit_margin_percentage(
        df,
        report
    )

    df = categorize_roas(
        df,
        report
    )

    df = categorize_ctr(
        df,
        report
    )

    df = categorize_quality_score(
        df,
        report
    )

    df = create_time_slot(
        df,
        report
    )

    df = categorize_engagement(
        df,
        report
    )

    df = create_campaign_stage(
        df,
        report
    )

    feature_engineering_summary(
        report
    )

    save_feature_engineered_dataset(
        df,
        FEATURE_ENGINEERED_DATA_PATH,
        report
    )

    report.save(
        REPORT_PATH
    )


if __name__ == "__main__":
    main()