import pandas as pd
import mysql.connector
from mysql.connector import Error
from pathlib import Path

from config import (
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME,
)

# ==========================================
# SQL DATABASE REPORT
# ==========================================



class SQLDatabaseReport:
    """
    Stores information about the SQL database creation process.
    """

    def __init__(self):
        self.dataset_loaded = False
        self.database_connected = False
        self.database_created = False
        self.table_created = False
        self.data_inserted = False

        self.rows_loaded = 0
        self.columns_loaded = 0

        self.rows_imported = 0
        self.columns_imported = 0

        self.verification_status = False

    def save(self, report_path: Path):
        """
        Save database report to a text file.
        """

        with open(report_path, "w") as file:
            file.write("=" * 60 + "\n")
            file.write("SQL DATABASE REPORT\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Dataset Loaded      : {self.dataset_loaded}\n")
            file.write(f"Database Connected  : {self.database_connected}\n")
            file.write(f"Database Created    : {self.database_created}\n")
            file.write(f"Table Created       : {self.table_created}\n")
            file.write(f"Data Inserted       : {self.data_inserted}\n\n")

            file.write(f"Rows Loaded         : {self.rows_loaded}\n")
            file.write(f"Columns Loaded      : {self.columns_loaded}\n")

            file.write(f"Rows Imported       : {self.rows_imported}\n")
            file.write(f"Columns Imported    : {self.columns_imported}\n\n")

            file.write(f"Verification Passed : {self.verification_status}\n")



# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PROCESSED_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
)

FEATURE_ENGINEERED_DATA_PATH = (
    PROCESSED_DATA_PATH
    / "featured_tech_advertising_campaigns.csv"
)

REPORT_PATH = (
    PROCESSED_DATA_PATH
    / "database_report.txt"
)



def load_dataset(
    file_path: Path,
    report: SQLDatabaseReport
) -> pd.DataFrame:
    """
    Load the feature engineered dataset.

    Args:
        file_path (Path): Path to the feature engineered dataset.
        report (SQLDatabaseReport): Report object.

    Returns:
        pd.DataFrame: Loaded dataset.
    """

    print("=" * 60)
    print("LOADING FEATURE ENGINEERED DATASET")
    print("=" * 60)

    try:
        df = pd.read_csv(file_path)

        report.dataset_loaded = True
        report.rows_loaded = len(df)
        report.columns_loaded = len(df.columns)

        print("Dataset loaded successfully.")
        print(f"Rows    : {report.rows_loaded}")
        print(f"Columns : {report.columns_loaded}\n")

        return df

    except Exception as e:
        print(f"Error loading dataset: {e}")
        raise


# ==========================================================
# DATABASE OPERATIONS
# ==========================================================

def connect_database(
    report: SQLDatabaseReport
):
    """
    Establish a connection to the MySQL server.

    Args:
        report (SQLDatabaseReport): Report object.

    Returns:
        tuple: MySQL connection and cursor.
    """

    print("=" * 60)
    print("CONNECTING TO MYSQL SERVER")
    print("=" * 60)

    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD
        )

        if connection.is_connected():
            cursor = connection.cursor()

            report.database_connected = True

            print("Successfully connected to MySQL server.\n")

            return connection, cursor

    except Error as e:
        print(f"Database connection failed: {e}")
        raise



def create_database(
    cursor,
    connection,
    report: SQLDatabaseReport
):
    """
    Create the project database if it does not already exist.

    Args:
        cursor: MySQL cursor object.
        connection: MySQL connection object.
        report (SQLDatabaseReport): Report object.
    """

    print("=" * 60)
    print("CREATING DATABASE")
    print("=" * 60)

    try:
        cursor.execute(
            f"""
            CREATE DATABASE IF NOT EXISTS {DB_NAME};
            """
        )

        connection.commit()

        report.database_created = True

        print(f"Database '{DB_NAME}' ready.\n")

    except Error as e:
        print(f"Error creating database: {e}")
        raise


def use_database(
    cursor
):
    """
    Select the project database.

    Args:
        cursor: MySQL cursor object.
    """

    print("=" * 60)
    print("SELECTING DATABASE")
    print("=" * 60)

    try:
        cursor.execute(f"USE {DB_NAME};")

        print(f"Using database '{DB_NAME}'.\n")

    except Error as e:
        print(f"Error selecting database: {e}")
        raise


def create_table(
    cursor,
    connection,
    report: SQLDatabaseReport
):
    """
    Create the advertising campaigns table if it does not already exist.

    Args:
        cursor: MySQL cursor object.
        connection: MySQL connection object.
        report (SQLDatabaseReport): Report object.
    """

    print("=" * 60)
    print("CREATING TABLE")
    print("=" * 60)

    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS advertising_campaigns (

                campaign_id VARCHAR(20) PRIMARY KEY,

                campaign_objective VARCHAR(50),
                platform VARCHAR(30),
                ad_placement VARCHAR(50),
                device_type VARCHAR(20),
                operating_system VARCHAR(20),
                creative_format VARCHAR(30),
                creative_size VARCHAR(30),
                ad_copy_length VARCHAR(20),

                has_call_to_action BOOLEAN,

                creative_emotion VARCHAR(30),
                creative_age_days INT,

                target_audience_age VARCHAR(30),
                target_audience_gender VARCHAR(20),
                audience_interest_category VARCHAR(50),
                income_bracket VARCHAR(30),
                purchase_intent_score VARCHAR(30),

                retargeting_flag BOOLEAN,

                start_date DATE,
                quarter TINYINT,
                day_of_week VARCHAR(15),
                hour_of_day TINYINT,
                campaign_day SMALLINT,

                quality_score TINYINT,

                actual_cpc DECIMAL(10,2),

                impressions INT,
                clicks INT,
                conversions INT,

                ad_spend DECIMAL(12,2),
                revenue DECIMAL(12,2),

                bounce_rate DECIMAL(5,2),
                avg_session_duration_seconds INT,
                pages_per_session DECIMAL(5,2),

                industry_vertical VARCHAR(50),
                budget_tier VARCHAR(30),

                CTR DECIMAL(8,4),
                CPC DECIMAL(10,2),
                conversion_rate DECIMAL(8,4),
                CPA DECIMAL(10,2),
                ROAS DECIMAL(8,2),

                profit DECIMAL(12,2),
                profit_margin_percentage DECIMAL(6,2),

                roas_category VARCHAR(30),
                ctr_category VARCHAR(30),
                quality_score_category VARCHAR(30),
                time_slot VARCHAR(30),
                engagement_category VARCHAR(30),
                campaign_stage VARCHAR(30)

            );
            """
        )

        connection.commit()

        report.table_created = True

        print("Table 'advertising_campaigns' created successfully.\n")

    except Error as e:
        print(f"Error creating table: {e}")
        raise

def insert_dataset(
    df: pd.DataFrame,
    cursor,
    connection,
    report: SQLDatabaseReport
):
    """
    Insert the feature engineered dataset into the MySQL table.

    Args:
        df (pd.DataFrame): Feature engineered dataset.
        cursor: MySQL cursor object.
        connection: MySQL connection object.
        report (SQLDatabaseReport): Report object.
    """

    print("=" * 60)
    print("INSERTING DATASET")
    print("=" * 60)

    try:

        
        df["start_date"] = pd.to_datetime(
            df["start_date"]
        ).dt.date

    
        df = df.where(
            pd.notnull(df),
            None
        )

        
        columns = ", ".join(df.columns)

        placeholders = ", ".join(
            ["%s"] * len(df.columns)
        )

        query = f"""
        INSERT INTO advertising_campaigns ({columns})
        VALUES ({placeholders})
        """

        
        data = list(
            df.itertuples(
                index=False,
                name=None
            )
        )

        # Remove existing data
        cursor.execute(
        "TRUNCATE TABLE advertising_campaigns;"
        )
        connection.commit()

        print("Existing data removed.")

        cursor.executemany(
            query,
            data
        )

        connection.commit()

        
        report.data_inserted = True
        report.rows_imported = len(df)
        report.columns_imported = len(df.columns)

        print(f"{cursor.rowcount} rows inserted successfully.")

    except Error as e:
        print(f"Error inserting dataset: {e}")
        raise



def verify_import(
    df: pd.DataFrame,
    cursor,
    report: SQLDatabaseReport
):
    """
    Verify that the dataset was imported successfully.

    Args:
        df (pd.DataFrame): Feature engineered dataset.
        cursor: MySQL cursor object.
        report (SQLDatabaseReport): Report object.
    """

    print("=" * 60)
    print("VERIFYING DATA IMPORT")
    print("=" * 60)

    try:

        cursor.execute(
            "SELECT COUNT(*) FROM advertising_campaigns;"
        )

        database_rows = cursor.fetchone()[0]

        print(f"Rows in CSV      : {len(df)}")
        print(f"Rows in Database : {database_rows}")

        if database_rows == len(df):

            report.verification_status = True

            print("Data verification successful.\n")

        else:

            report.verification_status = False

            print("Data verification failed.\n")

    except Error as e:
        print(f"Error verifying import: {e}")
        raise


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def main():
    """
    Main function for SQL database setup.
    """

    report = SQLDatabaseReport()

    connection = None
    cursor = None

    try:

        df = load_dataset(
            FEATURE_ENGINEERED_DATA_PATH,
            report
        )


        connection, cursor = connect_database(report)

        create_database(
            cursor,
            connection,
            report
        )

        use_database(
            cursor
        )

    
        create_table(
            cursor,
            connection,
            report
        )

        insert_dataset(
            df,
            cursor,
            connection,
            report
        )

        verify_import(
            df,
            cursor,
            report
        )

        report.save(REPORT_PATH)

        print("=" * 60)
        print("DATABASE SETUP COMPLETED SUCCESSFULLY")
        print("=" * 60)

    except Exception as e:
        print(f"\nDatabase setup failed: {e}")
        raise

    finally:

        if cursor is not None:
            cursor.close()
            print("MySQL cursor closed.")

        if connection is not None and connection.is_connected():
            connection.close()
            print("MySQL connection closed.")



if __name__ == "__main__":
    main()




