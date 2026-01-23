betrag = 6000.0
zins = 0.01
laufzeit: int = 35
kontostand = 0.0

i = 1
while i <= laufzeit:
    kontostand += betrag
    kontostand = kontostand * (1 + zins)
    i += 1

print(kontostand)
