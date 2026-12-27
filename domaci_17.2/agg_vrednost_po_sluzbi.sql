{% set zone = [1, 2, 3] %}

SELECT k.naziv AS naziv_kurirske_sluzbe,
       count(*) AS broj_dostava,
       round(sum(f.delivery_fee), 2) AS ukupan_iznos
       {% for zona in zone %}
       , sum(CASE WHEN f.dropoff_zona_key = '{{ zona }}' THEN 1 ELSE 0 END) AS zona_{{ zona }}
       {% endfor %}
FROM {{ ref('fact_dostave') }} f
LEFT JOIN {{ ref('dim_kurirska_sluzba') }} k
    ON f.sluzba_key = k.sluzba_key
GROUP BY k.naziv