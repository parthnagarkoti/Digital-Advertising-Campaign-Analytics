# Changelog


## [v0.9.0] - Business Queries

### Added

- Added `04_business_queries.sql` to analyze advertising campaign performance across key business dimensions.
- Implemented platform performance analysis with campaign, financial, and marketing KPIs.
- Added industry-level performance analysis to compare profitability, ROAS, CPA, and conversion efficiency.
- Implemented campaign objective analysis to evaluate the effectiveness of different marketing goals.
- Added target audience analysis to identify the highest-performing customer segments.
- Implemented device performance analysis to compare campaign results across different devices.
- Added geographic performance analysis to evaluate advertising effectiveness by location.
- Implemented seasonal performance analysis to identify trends in campaign performance across seasons.
- Added a Top Performing Campaigns report using Common Table Expressions (CTEs) and `ROW_NUMBER()` window function.
- Used weighted KPI calculations based on aggregate metrics to provide accurate business insights.
- Organized analytical queries into business-focused sections with descriptive documentation.

## [v0.8.0] - KPI Queries

### Added

- Added `03_kpi_queries.sql` to measure overall advertising campaign performance.
- Implemented campaign volume KPIs, including total campaigns, impressions, clicks, and conversions.
- Added financial KPIs such as total spend, revenue, profit, overall ROAS, and overall CPA.
- Added marketing KPIs, including overall CTR, CPC, and CPM.
- Added conversion KPIs, including overall conversion rate and revenue per conversion.
- Created an executive dashboard that consolidates key business and marketing metrics into a single query.
- Used weighted KPI calculations based on aggregate totals to provide accurate business insights.
- Applied `NULLIF()` safeguards to prevent divide-by-zero errors in KPI calculations.
- Organized queries into well-documented sections for improved readability and maintainability.

## [v0.7.0] - SQL Validation

### Added

- Added `02_validation.sql` for post-import database validation.
- Implemented a validation dashboard to summarize dataset integrity.
- Added business rule validation for spend, revenue, impressions, clicks, and conversions.
- Verified engineered metrics (CTR, CPC, CPA, and ROAS) against their calculated values.
- Added data range validation for key performance metrics.
- Included investigation queries to identify records violating business rules.
- Documented the validation workflow with structured sections and descriptive comments.

## [v0.6.0] - SQL Database Schema

### Added

- Created the initial SQL schema for the **Digital Advertising Campaign Analytics** database.
- Added `01_schema.sql` to define the database structure.
- Designed the `advertising_campaigns` table with appropriate data types and constraints.
- Added a primary key on `campaign_id` to ensure record uniqueness.
- Included fields for campaign information, audience attributes, performance metrics, and engineered features.
- Added support for derived business metrics including **CTR, CPC, CPA, ROAS, Profit, and Profit Margin**.
- Organized the schema with descriptive comments and logical sections to improve readability and maintainability.


## v0.5.0 — SQL Database ETL Pipeline

### Added

- Implemented automated MySQL ETL pipeline
- Added feature engineered dataset loading
- Added MySQL server connection management
- Added automated database creation
- Added automated database selection
- Added relational table creation with optimized schema
- Implemented bulk data loading using `executemany()`
- Added dynamic SQL query generation with parameterized placeholders
- Added automatic table refresh using `TRUNCATE TABLE`
- Added data import verification using SQL row count validation
- Added reusable SQL database reporting system
- Added database report export to text file
- Added graceful MySQL cursor and connection cleanup

---

## v0.4.0 — Feature Engineering Pipeline

### Added

- Implemented reusable feature engineering pipeline
- Engineered key digital marketing KPIs (CTR, CPC, Conversion Rate, CPA, ROAS)
- Added revenue-based profit calculation
- Added profit margin percentage feature
- Generated budget tier categorization
- Added campaign quality score categorization
- Added CTR performance categorization
- Added ROAS performance categorization
- Created campaign stage feature
- Added engagement category feature
- Generated campaign time slot feature
- Added quarter and campaign day features
- Exported feature engineered dataset
- Added feature engineering report generation

---

## v0.3.0 — Data Cleaning Pipeline

### Added

- Implemented reusable data cleaning pipeline
- Added missing value handling using median and mode imputation
- Added duplicate row removal
- Added whitespace trimming for text columns
- Optimized categorical columns using pandas category dtype
- Added cleaned dataset export
- Added cleaning report generation

---

## v0.2.0 — Data Validation Pipeline

### Added

- Implemented comprehensive dataset validation pipeline
- Added dataset overview and metadata reporting
- Added missing value analysis
- Added duplicate record detection
- Implemented business rule validation for advertising metrics
- Added configurable formula validation with tolerance checks
- Added reusable validation reporting system
- Generated detailed validation summary report
- Added validation report export to text file

---

## v0.1.0 — Initial Project Setup

### Added

- Established project directory structure
- Created Python pipeline modules
- Created SQL script templates
- Added project documentation templates
- Configured Git repository
- Initialized GitHub repository