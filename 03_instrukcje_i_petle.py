# ============================================================
#  MODUŁ 3 – Instrukcje warunkowe i pętle
# ============================================================

# ── INSTRUKCJE WARUNKOWE ──────────────────────────────────

print("=== if / elif / else ===")

ocena = 75

if ocena >= 90:
    wynik = "Celujący"
elif ocena >= 75:
    wynik = "Bardzo dobry"
elif ocena >= 60:
    wynik = "Dobry"
elif ocena >= 50:
    wynik = "Dostateczny"
else:
    wynik = "Niedostateczny"

print(f"Ocena {ocena}% -> {wynik}")

# Wyrażenie warunkowe (ternary)
x = 7
parzyste = "parzysta" if x % 2 == 0 else "nieparzysta"
print(f"{x} to liczba {parzyste}")

# match-case (Python 3.10+) – odpowiednik switch
print("\n=== match / case (Python 3.10+) ===")
kod_http = 404

match kod_http:
    case 200:
        opis = "OK"
    case 301 | 302:
        opis = "Przekierowanie"
    case 404:
        opis = "Nie znaleziono"
    case 500:
        opis = "Błąd serwera"
    case _:
        opis = "Nieznany kod"

print(f"HTTP {kod_http}: {opis}")

# ── PĘTLA FOR ────────────────────────────────────────────

print("\n=== Pętla for ===")

# iteracja po liście
owoce = ["jabłko", "banan", "czereśnia"]
for owoc in owoce:
    print(f"  Owoc: {owoc}")

# range(start, stop, krok)
print("\nrange(1, 10, 2):", end=" ")
for i in range(1, 10, 2):
    print(i, end=" ")
print()

# enumerate – indeks + wartość
print("\nenumerate:")
for i, owoc in enumerate(owoce, start=1):
    print(f"  {i}. {owoc}")

# zip – iteracja po dwóch kolekcjach równolegle
imiona = ["Anna", "Bartek", "Celina"]
wyniki = [85, 92, 78]
print("\nzip:")
for imie, wynik in zip(imiona, wyniki):
    print(f"  {imie}: {wynik} pkt")

# ── PĘTLA WHILE ──────────────────────────────────────────

print("\n=== Pętla while ===")
licznik = 1
while licznik <= 5:
    print(f"  licznik = {licznik}")
    licznik += 1

# while z flagą
print("\nwhile z flagą:")
aktywna = True
n = 10
while aktywna:
    print(f"  n={n}", end="")
    n -= 3
    if n <= 0:
        aktywna = False
        print("  -> STOP")
    else:
        print()

# ── BREAK, CONTINUE, ELSE ────────────────────────────────

print("\n=== break / continue / else ===")

# break – przerywa pętlę
print("Szukam pierwszej parzystej w [1,3,5,4,7]:")
for v in [1, 3, 5, 4, 7]:
    if v % 2 == 0:
        print(f"  Znaleziono: {v}")
        break

# continue – pomija bieżącą iterację
print("Liczby 1-8 bez parzystych:")
for v in range(1, 9):
    if v % 2 == 0:
        continue
    print(f"  {v}", end=" ")
print()

# else przy pętli – wykonuje się jeśli NIE było break
print("else w pętli for:")
for v in [1, 3, 5, 7]:
    if v % 2 == 0:
        print("  Znaleziono parzystą!")
        break
else:
    print("  Nie znaleziono parzystej – else wykonane")

# ── ZAGNIEŻDŻONE PĘTLE ───────────────────────────────────

print("\n=== Tabliczka mnożenia (3×3) ===")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"  {i}×{j}={i*j}", end="  ")
    print()

# ── LIST COMPREHENSION ───────────────────────────────────

print("\n=== List comprehension ===")
kwadraty = [x**2 for x in range(1, 8)]
print(f"  Kwadraty 1-7: {kwadraty}")

parzyste_kwadraty = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"  Kwadraty parzystych 1-10: {parzyste_kwadraty}")

# zagnieżdżone
macierz = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(f"  Macierz 3×3: {macierz}")
