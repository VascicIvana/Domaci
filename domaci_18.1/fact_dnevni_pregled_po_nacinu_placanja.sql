{{ config(
    materialized='incremental',
    unique_key=['datum_key', 'payment_type'],
    incremental_strategy='merge'
) }}

SELECT datum_key,
       payment_type,
       count(*) AS broj_dostava,
       sum(order_value) AS ukupna_vrednost,
       round(avg(order_value), 2) AS prosecna_vrednost
FROM {{ ref('fact_dostave') }}

{% if is_incremental() %}
WHERE datum_key >= (
    SELECT date_sub(max(datum_key), 1)
    FROM {{ this }}
)
{% endif %}

GROUP BY datum_key, payment_type