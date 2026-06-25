# ============================================================
#  MODUŁ 5 – Kolekcje: lista, krotka, zbiór, słownik
# ============================================================

# ══════════════════════════════════════════════════════════
#  LISTA (list) – mutowalna, zachowuje kolejność
# ══════════════════════════════════════════════════════════
print("=" * 50)
print("LISTA")
print("=" * 50)

owoce = ["jabłko", "banan", "czereśnia", "daktyl"]

# Dostęp i wycinki (slicing)
print(f"Lista: {owoce}")
print(f"  owoce[0]    = {owoce[0]}")
print(f"  owoce[-1]   = {owoce[-1]}")
print(f"  owoce[1:3]  = {owoce[1:3]}")
print(f"  owoce[::2]  = {owoce[::2]}")      # co drugi element
print(f"  owoce[::-1] = {owoce[::-1]}")     # odwrócona

# Modyfikacja
owoce.append("egzotyczny")
owoce.insert(1, "borówka")
print(f"\nPo append + insert: {owoce}")

owoce.remove("banan")
usuniete = owoce.pop(0)         # usuwa i zwraca element
print(f"Po remove + pop({usuniete!r}): {owoce}")

# Sortowanie
liczby = [5, 2, 8, 1, 9, 3, 7]
posortowane = sorted(liczby)             # zwraca nową listę
liczby.sort(reverse=True)               # sortuje w miejscu
print(f"\nsorted(oryg): {posortowane}")
print(f"sort(reverse): {liczby}")

# Przydatne metody
nums = [3, 1, 4, 1, 5, 9, 2, 6, 5]
print(f"\nLista: {nums}")
print(f"  len={len(nums)}, sum={sum(nums)}, min={min(nums)}, max={max(nums)}")
print(f"  count(1)={nums.count(1)}, count(5)={nums.count(5)}")
print(f"  index(9)={nums.index(9)}")

# Spłaszczanie i łączenie
a = [1, 2, 3]
b = [4, 5, 6]
print(f"\nŁączenie: {a + b}")
print(f"Powielanie: {a * 3}")

# ══════════════════════════════════════════════════════════
#  KROTKA (tuple) – niemutowalna, zachowuje kolejność
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("KROTKA")
print("=" * 50)

wspolrzedne = (52.23, 21.01)   # np. szerokość/długość geogr.
rgb = (255, 128, 0)

print(f"Punkt: {wspolrzedne}")
print(f"Kolor RGB: {rgb}")
print(f"  rgb[0]={rgb[0]}, rgb[-1]={rgb[-1]}")

# Rozpakowywanie
szerokosc, dlugosc = wspolrzedne
print(f"  szerokość={szerokosc}, długość={dlugosc}")

# Rozpakowywanie z gwiazdką
pierwszy, *srodek, ostatni = (1, 2, 3, 4, 5)
print(f"  pierwszy={pierwszy}, środek={srodek}, ostatni={ostatni}")

# Krotka z jednym elementem wymaga przecinka
singleton = (42,)
print(f"  Singleton: {singleton}  typ: {type(singleton)}")

# Zamiana lista <-> krotka
lista_z_krotki = list(rgb)
krotka_z_listy = tuple([10, 20, 30])
print(f"  list(rgb)={lista_z_krotki}, tuple([10,20,30])={krotka_z_listy}")

# ══════════════════════════════════════════════════════════
#  ZBIÓR (set) – unikalność, brak kolejności
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("ZBIÓR")
print("=" * 50)

zbior_a = {1, 2, 3, 4, 5}
zbior_b = {3, 4, 5, 6, 7}

print(f"A = {zbior_a}")
print(f"B = {zbior_b}")

# Operacje teorii mnogości
print(f"  A ∪ B (suma):        {zbior_a | zbior_b}")
print(f"  A ∩ B (przecięcie):  {zbior_a & zbior_b}")
print(f"  A \\ B (różnica):    {zbior_a - zbior_b}")
print(f"  A △ B (sym. różn.): {zbior_a ^ zbior_b}")

# Usuwanie duplikatów
z_duplikatami = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
unikalne = list(set(z_duplikatami))
print(f"\nUsunięcie duplikatów: {sorted(unikalne)}")

# Modyfikacja zbioru
s = {1, 2, 3}
s.add(4)
s.discard(2)     # nie rzuca błędu jeśli nie istnieje
print(f"Po add(4), discard(2): {s}")

# ══════════════════════════════════════════════════════════
#  SŁOWNIK (dict) – pary klucz-wartość
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("SŁOWNIK")
print("=" * 50)

student = {
    "imie": "Marta",
    "wiek": 22,
    "oceny": [4, 5, 3, 5, 4],
    "aktywny": True,
}

print(f"Słownik: {student}")

# Dostęp
print(f"  imie:    {student['imie']}")
print(f"  wiek:    {student.get('wiek')}")
print(f"  wydzial: {student.get('wydzial', 'brak danych')}")   # bezpieczny get

# Modyfikacja
student["wydzial"] = "Informatyka"
student["wiek"] += 1
del student["aktywny"]
print(f"\nPo modyfikacji: {student}")

# Iteracja
print("\nItaracja po kluczach:")
for klucz in student:
    print(f"  {klucz}")

print("\nIteracja po parach:")
for klucz, wartosc in student.items():
    print(f"  {klucz}: {wartosc}")

# Metody słownika
print(f"\nKlucze:   {list(student.keys())}")
print(f"Wartości: {list(student.values())}")

# Łączenie słowników (Python 3.9+)
dodatkowe = {"email": "marta@example.com", "rok": 3}
pelny = student | dodatkowe
print(f"\nPo scaleniu: {pelny}")

# Dict comprehension
kwadraty = {x: x**2 for x in range(1, 8)}
print(f"\nDict comprehension – kwadraty: {kwadraty}")

# defaultdict ze standardowej biblioteki
from collections import defaultdict, Counter, OrderedDict

tekst = "abracadabra"
zliczenie = Counter(tekst)
print(f"\nCounter('{tekst}'): {zliczenie}")
print(f"  Najpopularniejsze 3: {zliczenie.most_common(3)}")
