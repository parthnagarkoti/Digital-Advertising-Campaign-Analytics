from pathlib import Path

import pandas as pd

class CleaningReport:

    def __init__(self):
        self.lines = []

    def log(self, message=""):
        print(message)
        self.lines.append(message)

    def save(self, output_path: Path):
        with open(output_path, "w", encoding="utf-8") as file:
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

CLEANED_DATA_PATH = (
    PROCESSED_DATA_PATH
    / "cleaned_tech_advertising_campaigns.csv"
)

REPORT_PATH = PROCESSED_DATA_PATH / "cleaning_report.txt"


#===========================================
# LOAD DATASET
# ==========================================


def load_dataset(file_path: Path, report : CleaningReport) -> pd.DataFrame:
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
# CLEAN MISSING VALUES
# ==========================================

def clean_missing_values(
    df: pd.DataFrame,
    report: CleaningReport
) -> pd.DataFrame:
    """
    Handle missing values in the dataset.

    Numerical columns are filled with the median.
    Categorical columns are filled with the mode.
    """

    report.log("=" * 60)
    report.log("MISSING VALUE CLEANING")
    report.log("=" * 60)

    missing_count = df.isna().sum().sum()

    if missing_count == 0:
        report.log("No missing values detected.")
        report.log()
        return df

    numeric_columns = df.select_dtypes(include="number").columns
    categorical_columns = df.select_dtypes(include=["object", "category"]).columns

    for column in numeric_columns:
        if df[column].isna().any():
            df[column] = df[column].fillna(df[column].median())

    for column in categorical_columns:
        if df[column].isna().any():
            df[column] = df[column].fillna(df[column].mode()[0])

    report.log(f"Missing values handled : {missing_count}")
    report.log()

    return df

# ==========================================
# REMOVE DUPLICATES
# ==========================================

def remove_duplicates(
    df: pd.DataFrame,
    report: CleaningReport
) -> pd.DataFrame:
    """
    Remove duplicate rows from the dataset.
    """

    report.log("=" * 60)
    report.log("DUPLICATE REMOVAL")
    report.log("=" * 60)

    duplicate_count = df.duplicated().sum()

    if duplicate_count == 0:
        report.log("No duplicate rows detected.")
        report.log()
        return df

    df = df.drop_duplicates()

    report.log(f"Duplicate rows removed : {duplicate_count}")
    report.log()

    return df


# ==========================================
# TRIM WHITESPACE
# ==========================================

def trim_whitespace(
    df: pd.DataFrame,
    report: CleaningReport
) -> pd.DataFrame:
    """
    Remove leading and trailing whitespace
    from all text columns.
    """

    report.log("=" * 60)
    report.log("WHITESPACE CLEANING")
    report.log("=" * 60)

    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    report.log(f"Whitespace trimmed from {len(text_columns)} text columns.")
    report.log()

    return df

# ==========================================
# CATEGORICAL COLUMNS
# ==========================================

CATEGORICAL_COLUMNS = [
    "campaign_objective",
    "platform",
    "ad_placement",
    "device_type",
    "operating_system",
    "creative_format",
    "creative_size",
    "creative_emotion",
    "industry_vertical",
    "budget_tier",
    "location",
    "gender",
    "income_bracket",
    "day_of_week",
]


# ==========================================
# OPTIMIZE DATA TYPES
# ==========================================

def optimize_data_types(
    df: pd.DataFrame,
    report: CleaningReport
) -> pd.DataFrame:
    """
    Optimize categorical columns to reduce memory usage.
    """

    report.log("=" * 60)
    report.log("DATA TYPE OPTIMIZATION")
    report.log("=" * 60)

    converted_columns = 0

    for column in CATEGORICAL_COLUMNS:
        if column in df.columns:
            df[column] = df[column].astype("category")
            converted_columns += 1

    report.log(f"Categorical Columns Optimized : {converted_columns}")

    report.log()

    return df

# ==========================================
# SAVE CLEANED DATASET
# ==========================================

def save_cleaned_dataset(
    df: pd.DataFrame,
    output_path: Path,
    report: CleaningReport
) -> None:
    """
    Save the cleaned dataset.
    """

    df.to_csv(output_path, index=False)

    report.log("=" * 60)
    report.log("CLEANED DATASET SAVED")
    report.log("=" * 60)
    report.log(f"Output File : {output_path.name}")
    report.log(f"Rows        : {len(df):,}")
    report.log(f"Columns     : {len(df.columns)}")
    report.log()


# ==========================================
# CLEANING SUMMARY
# ==========================================

def cleaning_summary(
    report: CleaningReport
) -> None:
    """
    Display the cleaning summary.
    """

    report.log("=" * 60)
    report.log("CLEANING SUMMARY")
    report.log("=" * 60)
    report.log()
    report.log("Cleaning completed successfully.")
    report.log()


# ==========================================
# MAIN
# ==========================================

def main():
    """
    Execute the complete data cleaning pipeline.
    """
    report = CleaningReport()
    df = load_dataset(RAW_DATA_PATH, report)
    df = clean_missing_values(
        df,
        report
    )

    df = remove_duplicates(
        df,
        report
    )

    df = trim_whitespace(
        df,
        report
    )

    df = optimize_data_types(
        df,
        report
    )

    cleaning_summary(
        report
    )
    save_cleaned_dataset(
        df,
        CLEANED_DATA_PATH,
        report
    )


    report.save(
        REPORT_PATH
    )


if __name__ == "__main__":
    main()

