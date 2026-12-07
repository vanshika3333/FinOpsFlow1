
{{ config(materialized='table') }}

SELECT
    billing_date,
    provider,
    currency,
    COUNT(*) AS total_resources,
    SUM(cost) AS daily_total_cost,
    ROUND(AVG(cost), 2) AS average_cost

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    billing_date,
    provider,
    currency

ORDER BY
    billing_date,
    provider
