# Medallion arhitektura – BrzaKorpa

## 1. Uvod

Cilj Medallion arhitekture je organizovanje procesa obrade podataka kroz tri sloja: Bronze, Silver i Gold. Svaki sloj ima svoju ulogu – od čuvanja izvornih podataka, preko njihovog čišćenja i transformacije, do pripreme podataka za poslovnu analizu.

Tok obrade podataka za sistem dostave BrzaKorpa:

**Izvorni podaci → Bronze → Silver → Gold**

---

## 2. Bronze sloj – izvorni podaci

Bronze sloj predstavlja mesto za čuvanje podataka preuzetih iz izvornih fajlova, bez značajnih izmena njihovog sadržaja.

### Izvori podataka

Podaci se preuzimaju iz fajlova smeštenih u Databricks Volume-u:

`/Volumes/workspace/raw/fajlovi/`

Izvori obuhvataju:
- Dnevne CSV fajlove sa podacima o dostavama.
- Fajlove sa podacima o zonama dostave.
- Fajlove sa podacima o kurirskim službama.
- Ostale referentne fajlove potrebne za obradu.

### Tabele

Podaci se učitavaju u šemu `workspace.raw`.

Glavne tabele:
- `workspace.raw.dostave`
- Ostale tabele formirane na osnovu pojedinačnih izvornih fajlova.

### Dodatne kolone

Prilikom učitavanja dnevnih fajlova u tabelu `dostave` dodaje se kolona:

- `izvorni_fajl` – naziv fajla iz kojeg potiče svaki zapis.

Ova kolona omogućava praćenje porekla podataka i identifikaciju fajla iz kojeg je određeni zapis učitan.

---

## 3. Silver sloj – čišćenje i transformacija

Silver sloj sadrži očišćene, standardizovane i transformisane podatke koji su spremni za dalju analizu.

Podaci se preuzimaju iz Bronze sloja i obrađuju prema definisanim pravilima.

### Pravila čišćenja podataka o dostavama

Za tabelu `workspace.refined.dostave` primenjuju se sledeća pravila:

1. Uklanjanje dupliranih zapisa.
2. Uklanjanje redova kod kojih je `package_count = 0`.
3. Uklanjanje redova sa negativnom vrednošću `delivery_fee`.
4. Uklanjanje redova kod kojih je `delivery_distance` manji ili jednak 0, kao i većih od 100.
5. Uklanjanje zapisa kod kojih je vreme preuzimanja ili isporuke pre vremena poručivanja.
6. Konverzija kolone `delivery_fee` iz tekstualnog u numerički tip DOUBLE. Pri tome se decimalni zarez zamenjuje decimalnom tačkom.
7. Kreiranje nove kolone `trajanje_min`, koja predstavlja trajanje dostave u minutima, računato od preuzimanja do predaje porudžbine.

Kolona `izvorni_fajl` se izostavlja iz Silver tabele jer više nije potrebna za analitičku obradu.

### Referentne tabele

U Silver sloju formiraju se i standardizuju referentne tabele:

- `workspace.refined.zone_dostave` – sadrži identifikator lokacije, region i zonu dostave.
- `workspace.refined.kurirske_sluzbe` – sadrži identifikator kurirske službe, naziv i obećano vreme dostave.

Cilj Silver sloja je da obezbedi kvalitetne, konzistentne i pouzdane podatke za Gold sloj.

---

## 4. Gold sloj – analitičke tabele

Gold sloj sadrži agregirane podatke prilagođene poslovnom izveštavanju i donošenju odluka.

Predlažu se dve analitičke tabele:

### 4.1. `workspace.modeled.dostave_po_danu`

**Sadržaj tabele:**
- `dan` – datum dostave.
- `broj_dostava` – ukupan broj dostava tog dana.
- `ukupna_vrednost_porudžbina` – ukupna vrednost porudžbina tog dana.

**Poslovno pitanje:**

Kako se menja obim dostava i ukupna vrednost porudžbina tokom vremena i koji dani ostvaruju najveći obim poslovanja?

Ova tabela omogućava praćenje dnevnih rezultata i prepoznavanje perioda povećane ili smanjene aktivnosti.

### 4.2. `workspace.modeled.kasnjenja`

**Sadržaj tabele:**
- Region preuzimanja.
- Naziv kurirske službe.
- `broj_dostava` – ukupan broj dostava za datu kombinaciju regiona i kurirske službe.
- `procenat_kasnih` – procenat dostava koje su trajale duže od obećanog vremena.

Dostava se smatra zakašnjelom kada je `trajanje_min` veće od `obecano_vreme_min`.

Ukoliko za određenu kurirsku službu ne postoji odgovarajući zapis u referentnoj tabeli, dostava se zadržava u analizi i označava kao `Nepoznata`.

**Poslovno pitanje:**

U kojim regionima i kod kojih kurirskih službi dolazi do najvećeg procenta kašnjenja?

Ova tabela omogućava identifikaciju problema u procesu dostave i poređenje efikasnosti kurirskih službi po regionima.

---

## 5. Granularnost Gold tabela

Granularnost definiše šta predstavlja jedan red u tabeli.

### `dostave_po_danu`

Jedan red predstavlja jedan kalendarski dan.

Granularnost je dnevna, a podaci su agregirani na nivou datuma.

Izbor ove granularnosti omogućava poređenje dnevnog obima dostava i ukupne vrednosti porudžbina, kao i praćenje trendova kroz vreme.

### `kasnjenja`

Jedan red predstavlja kombinaciju regiona preuzimanja i kurirske službe.

Granularnost je na nivou regiona i kurirske službe.

Ovakav pristup omogućava poređenje procenta kašnjenja između različitih regiona i kurirskih službi. Takođe omogućava agregiranje rezultata na nivou regiona ili na nivou kurirske službe.

---

## 6. Zaključak

Medallion arhitektura omogućava organizovanu i pouzdanu obradu podataka u sistemu BrzaKorpa.

- **Bronze** čuva izvorne podatke i omogućava praćenje njihovog porekla.
- **Silver** obezbeđuje kvalitet podataka kroz čišćenje, standardizaciju i transformaciju.
- **Gold** pruža agregirane podatke za poslovnu analizu i donošenje odluka.

Podela na tri sloja olakšava održavanje sistema, kontrolu kvaliteta podataka i proširivanje analitičkih mogućnosti u budućnosti.
