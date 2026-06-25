# ============================================================
#  MODUŁ 4 – Funkcje
# ============================================================

# ── DEFINICJA I WYWOŁANIE ────────────────────────────────

def przywitaj(imie):
    """Wypisuje powitanie dla podanego imienia."""
    print(f"Cześć, {imie}!")

print("=== Podstawowa funkcja ===")
przywitaj("Anna")
przywitaj("Bartek")

# ── WARTOŚCI DOMYŚLNE ────────────────────────────────────

def potega(podstawa, wykladnik=2):
    """Zwraca podstawa ** wykladnik (domyślnie kwadrat)."""
    return podstawa ** wykladnik

print("\n=== Parametry domyślne ===")
print(f"potega(5)    = {potega(5)}")       # 25
print(f"potega(5, 3) = {potega(5, 3)}")   # 125

# ── ARGUMENTY POZYCYJNE I KLUCZOWE ──────────────────────

def opis_osoby(imie, wiek, miasto="Warszawa"):
    return f"{imie}, lat {wiek}, mieszka w {miasto}"

print("\n=== Argumenty kluczowe ===")
print(opis_osoby("Celina", 30))
print(opis_osoby(wiek=25, imie="Dawid", miasto="Kraków"))

# ── *args I **kwargs ─────────────────────────────────────

def suma(*liczby):
    """Sumuje dowolną liczbę argumentów."""
    return sum(liczby)

def info(**dane):
    """Wypisuje pary klucz=wartość."""
    for k, v in dane.items():
        print(f"  {k}: {v}")

print("\n=== *args ===")
print(f"suma(1,2,3)       = {suma(1, 2, 3)}")
print(f"suma(10,20,30,40) = {suma(10, 20, 30, 40)}")

print("\n=== **kwargs ===")
info(imie="Ewa", zawód="programistka", język="Python")

# ── ZWRACANIE WIELU WARTOŚCI ─────────────────────────────

def min_max(lista):
    """Zwraca minimalną i maksymalną wartość z listy."""
    return min(lista), max(lista)

print("\n=== Wiele wartości zwracanych ===")
dane = [4, 1, 9, 2, 7]
minimum, maksimum = min_max(dane)
print(f"Lista: {dane}  ->  min={minimum}, max={maksimum}")

# ── FUNKCJE LAMBDA ───────────────────────────────────────

print("\n=== Lambda ===")
kwadrat = lambda x: x ** 2
dodaj   = lambda a, b: a + b

print(f"kwadrat(7)  = {kwadrat(7)}")
print(f"dodaj(3, 4) = {dodaj(3, 4)}")

# lambda z sorted/map/filter
liczby = [5, 2, 8, 1, 9, 3]
posortowane = sorted(liczby, key=lambda x: -x)   # malejąco
print(f"Posortowane malejąco: {posortowane}")

kwadraty   = list(map(lambda x: x**2, range(1, 6)))
parzyste   = list(filter(lambda x: x % 2 == 0, range(1, 11)))
print(f"map – kwadraty 1-5:    {kwadraty}")
print(f"filter – parzyste 1-10: {parzyste}")

# ── REKURENCJA ────────────────────────────────────────────

def silnia(n):
    """Oblicza n! rekurencyjnie."""
    if n <= 1:
        return 1
    return n * silnia(n - 1)

def fibonacci(n):
    """Zwraca n-ty wyraz ciągu Fibonacciego (rekurencyjnie)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("\n=== Rekurencja ===")
for i in range(7):
    print(f"  silnia({i}) = {silnia(i)}")

print("Ciąg Fibonacciego (pierwsze 10):", [fibonacci(i) for i in range(10)])

# ── ZASIĘG ZMIENNYCH (SCOPE) ──────────────────────────────

zmienna_globalna = "globalny"

def pokaz_zasieg():
    zmienna_lokalna = "lokalny"
    print(f"\n=== Zasięg zmiennych ===")
    print(f"  Dostęp do globalnej: '{zmienna_globalna}'")
    print(f"  Zmienna lokalna:     '{zmienna_lokalna}'")

pokaz_zasieg()
# print(zmienna_lokalna)  # NameError – niewidoczna poza funkcją

# global i nonlocal
licznik = 0

def zwieksz():
    global licznik
    licznik += 1

zwieksz(); zwieksz(); zwieksz()
print(f"Licznik (global): {licznik}")

# ── DOMKNIĘCIA (CLOSURES) ─────────────────────────────────

def mnoznik(n):
    """Zwraca funkcję mnożącą przez n."""
    def wewnetrzna(x):
        return x * n
    return wewnetrzna

razy_3 = mnoznik(3)
razy_5 = mnoznik(5)

print(f"\n=== Domknięcia ===")
print(f"razy_3(7) = {razy_3(7)}")
print(f"razy_5(4) = {razy_5(4)}")

# ── DEKORATORY ────────────────────────────────────────────

def loguj(funkcja):
    """Dekorator – loguje wywołanie funkcji."""
    def wrapper(*args, **kwargs):
        print(f"  [LOG] Wywołano '{funkcja.__name__}' z args={args}")
        wynik = funkcja(*args, **kwargs)
        print(f"  [LOG] Wynik: {wynik}")
        return wynik
    return wrapper

@loguj
def dodaj(a, b):
    return a + b

print("\n=== Dekorator ===")
dodaj(10, 20)
