
{{ config(materialized='table') }}

SELECT
    provider,
    service,
    currency,
    COUNT(*) AS total_records,
    SUM(cost) AS total_cost,
    ROUND(AVG(cost), 2) AS average_cost,
    MIN(cost) AS minimum_cost,
    MAX(cost) AS maximum_cost

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    provider,
    service,
    currency

ORDER BY
    total_cost DESC
