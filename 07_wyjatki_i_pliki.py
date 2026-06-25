# ============================================================
#  MODUŁ 7 – Wyjątki i obsługa plików
# ============================================================

import os

# ══════════════════════════════════════════════════════════
#  OBSŁUGA WYJĄTKÓW
# ══════════════════════════════════════════════════════════
print("=" * 50)
print("WYJĄTKI")
print("=" * 50)

# ── Podstawowe try/except/else/finally ───────────────────

def dziel(a, b):
    try:
        wynik = a / b
    except ZeroDivisionError:
        print(f"  BŁĄD: dzielenie przez zero ({a}/{b})")
        return None
    except TypeError as e:
        print(f"  BŁĄD: zły typ – {e}")
        return None
    else:
        # Wykonuje się gdy NIE było wyjątku
        print(f"  {a} / {b} = {wynik:.4f}")
        return wynik
    finally:
        # Wykonuje się ZAWSZE
        print(f"  [finally] operacja zakończona")

print("\nDzielenie:")
dziel(10, 3)
dziel(5, 0)
dziel("a", 2)

# ── Wiele typów w jednym except ──────────────────────────

def parsuj(tekst):
    try:
        return int(tekst)
    except (ValueError, TypeError) as e:
        print(f"  Nie można sparsować '{tekst}': {e}")
        return None

print("\nParsowanie:")
for t in ["42", "3.14", "abc", None]:
    wynik = parsuj(t)
    if wynik is not None:
        print(f"  '{t}' -> {wynik}")

# ── Wyjątek bazowy Exception ─────────────────────────────

def ryzykowna_operacja(n):
    try:
        if n < 0:
            raise ValueError(f"n musi być >= 0, otrzymano {n}")
        if n == 0:
            raise ZeroDivisionError("nie wolno zerować")
        return 100 / n
    except Exception as e:
        print(f"  Złapano {type(e).__name__}: {e}")
        return None

print("\nRyzykowna operacja:")
for v in [5, 0, -3]:
    r = ryzykowna_operacja(v)
    if r is not None:
        print(f"  100 / {v} = {r}")

# ── Własne wyjątki ───────────────────────────────────────

class BlednaWartoscWieku(ValueError):
    """Wyjątek dla nieprawidłowego wieku."""
    def __init__(self, wiek, min_wiek=0, max_wiek=150):
        self.wiek = wiek
        super().__init__(
            f"Wiek {wiek} poza zakresem [{min_wiek}, {max_wiek}]"
        )

def sprawdz_wiek(wiek):
    if not isinstance(wiek, int):
        raise TypeError(f"Wiek musi być int, otrzymano {type(wiek).__name__}")
    if wiek < 0 or wiek > 150:
        raise BlednaWartoscWieku(wiek)
    return f"Wiek {wiek} jest prawidłowy"

print("\nWłasne wyjątki:")
for w in [25, -1, 200, "trzydzieści"]:
    try:
        print(f"  {sprawdz_wiek(w)}")
    except BlednaWartoscWieku as e:
        print(f"  BlednaWartoscWieku: {e}")
    except TypeError as e:
        print(f"  TypeError: {e}")

# ── raise ... from (chained exceptions) ─────────────────

print("\nŁańcuchowanie wyjątków:")
try:
    try:
        int("nie_liczba")
    except ValueError as original:
        raise RuntimeError("Błąd konwersji danych wejściowych") from original
except RuntimeError as e:
    print(f"  RuntimeError: {e}")
    print(f"  Przyczyna: {e.__cause__}")

# ══════════════════════════════════════════════════════════
#  OBSŁUGA PLIKÓW
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("PLIKI")
print("=" * 50)

SCIEZKA_TXT  = "dane_testowe.txt"
SCIEZKA_CSV  = "wyniki.csv"

# ── Zapis do pliku tekstowego ────────────────────────────

linie = [
    "Imię,Wiek,Ocena",
    "Anna,22,5.0",
    "Bartek,25,4.5",
    "Celina,21,4.0",
    "Dawid,23,3.5",
]

# Kontekst with gwarantuje zamknięcie pliku
with open(SCIEZKA_TXT, "w", encoding="utf-8") as f:
    for linia in linie:
        f.write(linia + "\n")

print(f"\nZapisano {len(linie)} linii do '{SCIEZKA_TXT}'")

# ── Odczyt pliku – cały naraz ────────────────────────────

with open(SCIEZKA_TXT, "r", encoding="utf-8") as f:
    zawartosc = f.read()

print(f"\nZawartość '{SCIEZKA_TXT}':\n{zawartosc.strip()}")

# ── Odczyt linia po linii ────────────────────────────────

print("Odczyt linia po linii:")
with open(SCIEZKA_TXT, "r", encoding="utf-8") as f:
    naglowek = f.readline().strip()
    print(f"  Nagłówek: {naglowek}")
    for linia in f:
        imie, wiek, ocena = linia.strip().split(",")
        print(f"  {imie:10s} | wiek={wiek} | ocena={ocena}")

# ── Dopisywanie do pliku ─────────────────────────────────

with open(SCIEZKA_TXT, "a", encoding="utf-8") as f:
    f.write("Ewa,24,5.0\n")

print(f"\nDopisano rekord Ewy do pliku")

# ── Zapis i odczyt CSV ze standardową biblioteką ─────────

import csv

studenci = [
    {"imie": "Anna",   "wiek": 22, "ocena": 5.0},
    {"imie": "Bartek", "wiek": 25, "ocena": 4.5},
    {"imie": "Celina", "wiek": 21, "ocena": 4.0},
]

with open(SCIEZKA_CSV, "w", newline="", encoding="utf-8") as f:
    pisarz = csv.DictWriter(f, fieldnames=["imie", "wiek", "ocena"])
    pisarz.writeheader()
    pisarz.writerows(studenci)

print(f"\nZapisano CSV: '{SCIEZKA_CSV}'")

with open(SCIEZKA_CSV, "r", encoding="utf-8") as f:
    czytnik = csv.DictReader(f)
    print("Odczytano z CSV:")
    for wiersz in czytnik:
        print(f"  {wiersz}")

# ── Operacje na ścieżkach (pathlib) ──────────────────────

from pathlib import Path

print("\nOperacje na ścieżkach (pathlib):")
p = Path(SCIEZKA_TXT)
print(f"  Ścieżka:    {p.resolve()}")
print(f"  Istnieje:   {p.exists()}")
print(f"  Rozmiar:    {p.stat().st_size} bajtów")
print(f"  Rozszerzenie: {p.suffix}")
print(f"  Nazwa:      {p.name}")
print(f"  Stem:       {p.stem}")

# Lista plików .py w bieżącym katalogu
py_files = sorted(Path(".").glob("*.py"))
print(f"\nPliki .py w katalogu bieżącym:")
for plik in py_files:
    print(f"  {plik}")

# ── Sprzątanie plików tymczasowych ───────────────────────

for tmp in [SCIEZKA_TXT, SCIEZKA_CSV]:
    if os.path.exists(tmp):
        os.remove(tmp)
        print(f"\nUsunięto plik tymczasowy: {tmp}")
