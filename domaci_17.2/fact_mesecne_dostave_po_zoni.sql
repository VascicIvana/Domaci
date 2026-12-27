{{ config(
    materialized='incremental',
    unique_key=['mesec_key', 'zona_key'],
    incremental_strategy='merge'
) }}

SELECT date_format(datum_key, 'yyyy-MM') AS mesec_key,
       pickup_zona_key AS zona_key,
       count(delivery_id) AS broj_dostava,
       sum(delivery_distance) AS ukupna_udaljenost_km,
       round(avg(delivery_distance), 2) AS prosecna_udaljenost_km
FROM {{ ref('fact_dostave') }}
GROUP BY date_format(datum_key, 'yyyy-MM'),
         pickup_zona_key