
{{ config(materialized='view') }}

SELECT
    CAST(billing_date AS DATE) AS billing_date,
    TRIM(provider) AS provider,
    TRIM(service) AS service,
    TRIM(resource_id) AS resource_id,
    CAST(cost AS DOUBLE) AS cost,
    UPPER(currency) AS currency,
    LOWER(TRIM(environment)) AS environment,
    LOWER(TRIM(team)) AS team

FROM cloud_billing
