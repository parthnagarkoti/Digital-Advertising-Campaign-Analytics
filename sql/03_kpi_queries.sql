/*
============================================================
DIGITAL ADVERTISING CAMPAIGN ANALYTICS
KPI Queries
============================================================
Description:
Calculates key performance indicators (KPIs) to evaluate
campaign performance, marketing effectiveness, financial
outcomes, and overall business performance.

Author  : Parth Nagarkoti
Version : v0.8.0
============================================================
*/

/*=======================================================================================
  SECTION 1 : CAMPAIGN VOLUME KPIs
=======================================================================================*/

SELECT
    COUNT(*) AS total_campaigns,
    SUM(impressions) AS total_impressions,
    SUM(clicks) AS total_clicks,
    SUM(conversions) AS total_conversions
FROM advertising_campaigns;


/*=======================================================================================
  SECTION 2 : FINANCIAL KPIs
=======================================================================================*/

SELECT
    ROUND(SUM(spend), 2) AS total_spend,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(ROAS), 2) AS average_roas,
    ROUND(AVG(CPA), 2) AS average_cpa
FROM advertising_campaigns;


/*=======================================================================================
  SECTION 3 : MARKETING KPIs
=======================================================================================*/

SELECT
    ROUND(
        (SUM(clicks) * 100.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS overall_ctr,

    ROUND(
        SUM(spend) / NULLIF(SUM(clicks), 0),
        2
    ) AS overall_cpc,

    ROUND(
        (SUM(spend) * 1000.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS overall_cpm

FROM advertising_campaigns;


/*=======================================================================================
  SECTION 4 : CONVERSION KPIs
=======================================================================================*/

SELECT
    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS overall_conversion_rate,

    ROUND(
        SUM(revenue) / NULLIF(SUM(conversions), 0),
        2
    ) AS revenue_per_conversion

FROM advertising_campaigns;


/*=======================================================================================
  SECTION 5 : EXECUTIVE DASHBOARD
=======================================================================================*/

SELECT
    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        (SUM(profit) * 100.0) / NULLIF(SUM(revenue), 0),
        2
    ) AS overall_profit_margin,

    ROUND(
        (SUM(clicks) * 100.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS overall_ctr,

    ROUND(
        SUM(spend) / NULLIF(SUM(clicks), 0),
        2
    ) AS overall_cpc,

    ROUND(
        (SUM(spend) * 1000.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS overall_cpm,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS overall_conversion_rate,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS overall_roas,

    ROUND(
        SUM(spend) / NULLIF(SUM(conversions), 0),
        2
    ) AS overall_cpa

FROM advertising_campaigns;