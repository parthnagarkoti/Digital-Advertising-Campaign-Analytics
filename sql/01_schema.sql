/*
============================================================
DIGITAL ADVERTISING CAMPAIGN ANALYTICS
Database Schema
============================================================
Description:
Creates the database and advertising_campaigns table.

Author  : Parth Nagarkoti
Version : v0.5.0
============================================================
*/

-- =========================================================
-- DROP EXISTING DATABASE (Optional)
-- =========================================================
DROP DATABASE IF EXISTS digital_advertising_campaigns;

-- =========================================================
-- CREATE DATABASE
-- =========================================================
CREATE DATABASE digital_advertising_campaigns;

-- =========================================================
-- SELECT DATABASE
-- =========================================================
USE digital_advertising_campaigns;

-- =========================================================
-- CREATE MAIN TABLE
-- =========================================================

CREATE TABLE IF NOT EXISTS advertising_campaigns (

    -- ============================================================
    -- Campaign Information
    -- ============================================================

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

    -- ============================================================
    -- Audience Information
    -- ============================================================

    target_audience_age VARCHAR(30),
    target_audience_gender VARCHAR(20),
    audience_interest_category VARCHAR(50),
    income_bracket VARCHAR(30),
    purchase_intent_score VARCHAR(30),

    retargeting_flag BOOLEAN,

    -- ============================================================
    -- Time & Campaign Duration
    -- ============================================================

    start_date DATE,
    quarter TINYINT,
    day_of_week VARCHAR(15),
    hour_of_day TINYINT,
    campaign_day SMALLINT,

    -- ============================================================
    -- Campaign Quality
    -- ============================================================

    quality_score TINYINT,

    actual_cpc DECIMAL(10,2),

    -- ============================================================
    -- Raw Performance Metrics
    -- ============================================================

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

    -- ============================================================
    -- Engineered Performance Metrics
    -- ============================================================

    CTR DECIMAL(8,4),
    CPC DECIMAL(10,2),
    conversion_rate DECIMAL(8,4),
    CPA DECIMAL(10,2),
    ROAS DECIMAL(8,2),

    profit DECIMAL(12,2),
    profit_margin_percentage DECIMAL(6,2),

    -- ============================================================
    -- Engineered Categorical Features
    -- ============================================================

    roas_category VARCHAR(30),
    ctr_category VARCHAR(30),
    quality_score_category VARCHAR(30),
    time_slot VARCHAR(30),
    engagement_category VARCHAR(30),
    campaign_stage VARCHAR(30)

);