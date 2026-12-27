{{ config(materialized='view') }}

SELECT payment_type,
       count(*) AS broj_dostava,
       sum(order_value) AS ukupna_vrednost,
       round(avg(order_value), 2) AS prosecna_vrednost_dostave,
       round(count(*) * 100.0 / 
           (SELECT count(*) FROM {{ ref('fact_dostave') }}), 2) AS procenat_u_ukupnom_broju
FROM {{ ref('fact_dostave') }}
GROUP BY payment_type