SELECT {{ kategorija_trajanja('trajanje_min') }} AS kategorija_trajanja,
       count(*) AS broj_dostava,
       sum(order_value) AS ukupna_vrednost,
       round(avg(order_value), 2) AS prosecna_vrednost
FROM {{ ref('fact_dostave') }}
WHERE order_value > {{ var('minimalna_vrednost') }}
GROUP BY 1