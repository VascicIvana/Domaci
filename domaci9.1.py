#  Zadatak 1
#
# Napisati funkciju safe_divide(a: float, b: float) -> float | None
# koja vraća rezultat deljenja dva broja.
#
# - Ako je deljenje moguće, funkcija vraća rezultat.
# - Ako pokušamo da delimo nulom, funkcija vraća None.
# - Koristiti try i except.
#
# Primer:
# safe_divide(10, 2)  # 5.0
# safe_divide(10, 0)  # None


def safe_divide(a: float, b: float):
    try:
        divide = a / b
        return divide
    except ZeroDivisionError:
        return None
    
print(safe_divide(10, 2))
print(safe_divide(10, 0))


# Napisati funkciju safe_int(value: str) -> int | None
# koja pokušava da pretvori string u ceo broj.
#
# - Ako je konverzija uspešna, funkcija vraća ceo broj.
# - Ako konverzija nije moguća, funkcija vraća None.
# - Koristiti try i except.
#
# Primer:
# safe_int("25")    # 25
# safe_int("-10")   # -10
# safe_int("abc")   # None

def safe_int(value: str):
    try:
        return int(value)
    except ValueError:
        return None
print(safe_int("25"))
print(safe_int("-10"))
print(safe_int("abc"))




# Napisati funkciju get_grade(grades: dict, student: str) -> int | None
# koja iz rečnika (dictionary) pronalazi ocenu određenog učenika.
#
# - Funkcija prima rečnik sa učenicima i njihovim ocenama.
# - Prima ime učenika čiju ocenu treba pronaći.
# - Ako učenik postoji u rečniku, funkcija vraća njegovu ocenu.
# - Ako učenik ne postoji u rečniku, funkcija vraća None.
# - Koristiti try i except za obradu greške KeyError.
#
# Primer:
# grades = {"Ana": 5, "Marko": 4, "Jovana": 5}
#
# get_grade(grades, "Ana")     # 5
# get_grade(grades, "Marko")   # 4
# get_grade(grades, "Petar")   # None


def get_grade(grades: dict, student: str):
    try:
        return grades[student]
    except KeyError:
        return None
    
grades = {"Ana": 5, "Marko": 4, "Jovana": 5}

print(get_grade(grades, "Ana"))
print(get_grade(grades, "Marko"))
print(get_grade(grades, "Petar"))




# Napisati funkciju sum_numbers(values: list) -> float
# koja vraća zbir svih elemenata liste koji mogu da se pretvore u brojeve.
#
# - Elemente liste potrebno je pretvoriti u float.
# - Ako neki element nije moguće pretvoriti u broj, preskočiti ga.
# - Koristiti try i except.
#
# Primer:
# sum_numbers(['10', '5.5', 'abc', '3', 'hello'])  # 18.5

def sum_numbers(values: list) -> float:
    zbir = 0
    for value in values:
        try:
            broj = float(value)
            zbir = zbir + broj
        except ValueError:
            pass
    return zbir
print(sum_numbers(['10', '5.5', 'abc', '3', 'hello']))






# Napisati funkciju get_age(csv_line: str) -> int | None
# koja iz CSV reda izdvaja godine.
#
# - Funkcija prima jedan string koji predstavlja CSV red.
# - Koristiti split() za razdvajanje podataka.
# - Koristiti len() za proveru broja elemenata.
# - Koristiti int() za konverziju godina u ceo broj.
# - Ako konverzija nije moguća, obraditi grešku ValueError.
# print(get_age("Ana,22"))      
# print(get_age("Marko,abc"))   
# print(get_age("Jovana"))   

def get_age(csv_line: str):
    try:
        podaci = csv_line.split(",")
        if len(podaci) != 2:
            return None
        godine = int(podaci[1])
        return godine
    except ValueError:
        return None
print(get_age("Ana,22"))      
print(get_age("Marko,abc"))   
print(get_age("Jovana"))       




