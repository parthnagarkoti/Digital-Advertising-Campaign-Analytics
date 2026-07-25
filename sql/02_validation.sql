/*
============================================================
DIGITAL ADVERTISING CAMPAIGN ANALYTICS
Database Validation
============================================================
Description:
Performs post-import validation to verify business rules,
engineered metrics, and data integrity.

Author  : Parth Nagarkoti
Version : v0.7.0
============================================================
*/

/*=======================================================================================
  SECTION 1 : VALIDATION DASHBOARD
=======================================================================================*/

SELECT
    NOW() AS validation_timestamp,
    COUNT(*) AS total_records,
    COUNT(DISTINCT campaign_id) AS total_campaigns,
    COUNT(DISTINCT platform) AS total_platforms,
    COUNT(DISTINCT industry) AS total_industries,
    COUNT(DISTINCT campaign_objective) AS campaign_objectives
FROM advertising_campaigns;

/*=======================================================================================
  SECTION 2 : BUSINESS RULE VALIDATION
=======================================================================================*/

SELECT
    SUM(CASE WHEN spend < 0 THEN 1 ELSE 0 END) AS negative_spend,
    SUM(CASE WHEN revenue < 0 THEN 1 ELSE 0 END) AS negative_revenue,
    SUM(CASE WHEN impressions < clicks THEN 1 ELSE 0 END) AS clicks_exceed_impressions,
    SUM(CASE WHEN clicks < conversions THEN 1 ELSE 0 END) AS conversions_exceed_clicks
FROM advertising_campaigns;


/*=======================================================================================
  SECTION 3 : ENGINEERED METRIC VALIDATION
=======================================================================================*/

SELECT
    SUM(
        CASE
            WHEN ABS(CTR - ((clicks * 100.0) / NULLIF(impressions,0))) > 0.01
            THEN 1 ELSE 0
        END
    ) AS ctr_mismatch,

    SUM(
        CASE
            WHEN ABS(CPC - (spend / NULLIF(clicks,0))) > 0.01
            THEN 1 ELSE 0
        END
    ) AS cpc_mismatch,

    SUM(
        CASE
            WHEN ABS(CPA - (spend / NULLIF(conversions,0))) > 0.01
            THEN 1 ELSE 0
        END
    ) AS cpa_mismatch,

    SUM(
        CASE
            WHEN ABS(ROAS - (revenue / NULLIF(spend,0))) > 0.01
            THEN 1 ELSE 0
        END
    ) AS roas_mismatch

FROM advertising_campaigns;


/*=======================================================================================
  SECTION 4 : DATA RANGE VALIDATION
=======================================================================================*/

SELECT
    SUM(CASE WHEN CTR < 0 OR CTR > 100 THEN 1 ELSE 0 END) AS invalid_ctr,

    SUM(CASE WHEN CPC < 0 THEN 1 ELSE 0 END) AS invalid_cpc,

    SUM(CASE WHEN CPA < 0 THEN 1 ELSE 0 END) AS invalid_cpa,

    SUM(CASE WHEN ROAS < 0 THEN 1 ELSE 0 END) AS invalid_roas,

    SUM(CASE WHEN profit_margin < -100  THEN 1 ELSE 0 END)
        AS invalid_profit_margin

FROM advertising_campaigns;


/*=======================================================================================
  SECTION 5 : INVESTIGATION QUERIES
=======================================================================================*/

-- Clicks greater than impressions
SELECT *
FROM advertising_campaigns
WHERE clicks > impressions;

-- Conversions greater than clicks
SELECT *
FROM advertising_campaigns
WHERE conversions > clicks;

-- Negative spend
SELECT *
FROM advertising_campaigns
WHERE spend < 0;

-- Negative revenue
SELECT *
FROM advertising_campaigns
WHERE revenue < 0;

-- Invalid CTR
SELECT *
FROM advertising_campaigns
WHERE CTR < 0
   OR CTR > 100;

-- Invalid CPC
SELECT *
FROM advertising_campaigns
WHERE CPC < 0;

-- Invalid CPA
SELECT *
FROM advertising_campaigns
WHERE CPA < 0;

-- Invalid ROAS
SELECT *
FROM advertising_campaigns
WHERE ROAS < 0;

