#  Zadatak 1.1 – Analiza rezultata utakmica
#
# Pronaći sve utakmice u kojima su oba tima postigla
# bar po jedan gol.
#
# Koristiti kolone:
# - home_goals – broj golova domaćeg tima
# - away_goals – broj golova gostujućeg tima
#
# Uslov:
# - home_goals mora biti veći od 0
# - away_goals mora biti veći od 0
#
# Prikazati sve utakmice koje ispunjavaju ove uslove.

both_scored = m.loc[
    (m["home_goals"] > 0) & (m["away_goals"] > 0)
]
display(both_scored)
print("Broj utakmica:", len(both_scored))


# Zadatak 1.2
# Pronaći sve utakmice u kojima je domaćin pobedio
# sa tačno jednom golom razlike.
#
# Uslov:
# - Broj golova domaćina mora biti veći od broja golova gosta.
# - Razlika između postignutih golova mora biti tačno 1.

home_wins_one_goal = m.loc[
    (m["home_goals"] - m["away_goals"]) == 1
]

display(home_wins_one_goal)

print("Broj utakmica:", len(home_wins_one_goal))



# Zadatak 1.3
# Izračunati koliko utakmica je završeno rezultatom 0:0.
#
# Uslov:
# - home_goals mora biti jednako 0.
# - away_goals mora biti jednako 0.
#
# Prikazati broj takvih utakmica.

goalless_matches = m.loc[
    (m["home_goals"] == 0) & (m["away_goals"] == 0)
]

display(goalless_matches)

print("Broj utakmica završenih rezultatom 0:0:", len(goalless_matches))