
{{ config(materialized='table') }}

SELECT
    provider,
    service,
    resource_id,
    environment,
    team,

    CASE
        WHEN environment IS NULL OR TRIM(environment) = ''
        THEN 1 ELSE 0
    END AS missing_environment_tag,

    CASE
        WHEN team IS NULL OR TRIM(team) = ''
        THEN 1 ELSE 0
    END AS missing_team_tag,

    CASE
        WHEN environment IS NULL OR TRIM(environment) = ''
          OR team IS NULL OR TRIM(team) = ''
        THEN 'Non-Compliant'
        ELSE 'Compliant'
    END AS compliance_status

FROM {{ ref('stg_cloud_billing') }}
