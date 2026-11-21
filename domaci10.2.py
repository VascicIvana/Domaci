1.

korisnici = np.array([120, 135, 150, 145, 180, 200, 190, 210, 225, 205, 195, 230])
print(korisnici[4])
print(korisnici[-4:])
print(korisnici.sum())
print(korisnici.mean())
print(korisnici.argmax())


2.

serveri = np.array([
    [45, 60, 70],
    [55, 75, 65],
    [80, 85, 90],
    [30, 50, 40],
    [65, 70, 75]
])
print(serveri.shape)
print(serveri.shape[0])
print(serveri.shape[1])
print(serveri.mean(axis=0))
print(serveri.mean(axis=1))
print(serveri.mean(axis=1).argmax())

3.

vremena = np.array([35, 45, 120, 80, 55, 110, 25, 95, 130, 60, 40, 105, 75, 150, 50])
print(vremena[vremena > 100])
print(vremena[(vremena >= 40) & (vremena <= 100)])
print((vremena < 50).sum())
print(np.where(vremena > 100))
print(vremena.mean())

4.

prihodi = np.array([
    [1200, 1500, 1300, 1600, 1800, 1700],
    [2000, 2100, 1900, 2200, 2300, 2400],
    [900, 1100, 1000, 1200, 1300, 1400],
    [1500, 1400, 1600, 1700, 1800, 1900]
])

print(prihodi.sum(axis=1))
print(prihodi.sum(axis=0))
print(prihodi.sum(axis=1).argmax())
print(prihodi.sum(axis=0).argmax())
print(prihodi.mean(axis=1))
print(prihodi.mean(axis=0))

5.

temperature = np.array([18, 22, np.nan, 15, -25, 30, 55, 12, np.nan, 28, 19, -22, 35, 24, 60])

print(np.isnan(temperature))
print((temperature < -20) | (temperature > 50))
print(np.where((temperature < -20) | (temperature > 50)))
print((np.isnan(temperature).sum()) + ((temperature < -20) | (temperature > 50)).sum())
print(((np.isnan(temperature).sum() + ((temperature < -20) | (temperature > 50)).sum()) / len(temperature)) * 100)
temperature[~np.isnan(temperature) & (temperature >= -20) & (temperature <= 50)]
print(temperature[~np.isnan(temperature) & (temperature >= -20) & (temperature <= 50)].mean())