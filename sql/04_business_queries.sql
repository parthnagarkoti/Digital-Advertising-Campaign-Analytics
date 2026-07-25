/*
============================================================
DIGITAL ADVERTISING CAMPAIGN ANALYTICS
Business Queries
============================================================
Description:
Analyzes campaign performance across platforms, industries,
audiences, devices, locations, and business objectives to
generate actionable marketing insights.

Author  : Parth Nagarkoti
Version : v0.9.0
============================================================
*/

/*=======================================================================================
  SECTION 1 : PLATFORM PERFORMANCE
=======================================================================================*/

SELECT
    platform,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        (SUM(clicks) * 100.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS ctr,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY platform

ORDER BY roas DESC;


/*=======================================================================================
  SECTION 2 : INDUSTRY ANALYSIS
=======================================================================================*/

SELECT
    industry,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        SUM(spend) / NULLIF(SUM(conversions), 0),
        2
    ) AS cpa,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY industry

ORDER BY total_profit DESC;

/*=======================================================================================
  SECTION 3 : CAMPAIGN OBJECTIVE ANALYSIS
=======================================================================================*/

SELECT
    campaign_objective,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        SUM(spend) / NULLIF(SUM(conversions), 0),
        2
    ) AS cpa,

    ROUND(
        (SUM(clicks) * 100.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS ctr,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY campaign_objective

ORDER BY roas DESC;

/*=======================================================================================
  SECTION 4 : AUDIENCE ANALYSIS
=======================================================================================*/

SELECT
    target_audience,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        SUM(spend) / NULLIF(SUM(conversions), 0),
        2
    ) AS cpa,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY target_audience

ORDER BY roas DESC;

/*=======================================================================================
  SECTION 5 : DEVICE PERFORMANCE
=======================================================================================*/

SELECT
    device,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        (SUM(clicks) * 100.0) / NULLIF(SUM(impressions), 0),
        2
    ) AS ctr,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY device

ORDER BY roas DESC;


/*=======================================================================================
  SECTION 6 : GEOGRAPHIC ANALYSIS
=======================================================================================*/

SELECT
    location,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        SUM(spend) / NULLIF(SUM(conversions), 0),
        2
    ) AS cpa

FROM advertising_campaigns

GROUP BY location

ORDER BY total_profit DESC;

/*=======================================================================================
  SECTION 7 : SEASONAL PERFORMANCE
=======================================================================================*/

SELECT
    season,

    COUNT(*) AS total_campaigns,

    ROUND(SUM(spend), 2) AS total_spend,

    ROUND(SUM(revenue), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(revenue) / NULLIF(SUM(spend), 0),
        2
    ) AS roas,

    ROUND(
        (SUM(conversions) * 100.0) / NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate

FROM advertising_campaigns

GROUP BY season

ORDER BY roas DESC;


/*=======================================================================================
  SECTION 8 : TOP PERFORMING CAMPAIGNS
=======================================================================================*/

WITH ranked_campaigns AS (

    SELECT
        campaign_id,
        platform,
        industry,
        campaign_objective,
        spend,
        revenue,
        profit,

        ROUND(
            revenue / NULLIF(spend, 0),
            2
        ) AS roas,

        ROW_NUMBER() OVER (
            ORDER BY revenue / NULLIF(spend, 0) DESC
        ) AS campaign_rank

    FROM advertising_campaigns

)

SELECT *

FROM ranked_campaigns

WHERE campaign_rank <= 10;
