"""
main.py – Uruchamia wszystkie moduły projektu „Podstawy Pythona"

Użycie:
    python main.py          # uruchamia wszystkie moduły
    python main.py 1 3 5    # uruchamia tylko wybrane moduły (1, 3, 5)
"""

import sys
import importlib
import traceback

MODULY = [
    ("01_zmienne_i_typy",    "Zmienne i typy danych"),
    ("02_operatory",         "Operatory i wyrażenia"),
    ("03_instrukcje_i_petle","Instrukcje warunkowe i pętle"),
    ("04_funkcje",           "Funkcje"),
    ("05_kolekcje",          "Kolekcje (lista, krotka, zbiór, słownik)"),
    ("06_klasy_oop",         "Klasy i programowanie obiektowe"),
    ("07_wyjatki_i_pliki",   "Wyjątki i obsługa plików"),
]

SEPARATOR = "━" * 60


def uruchom_modul(numer: int, nazwa_pliku: str, tytul: str) -> bool:
    print(f"\n{SEPARATOR}")
    print(f"  MODUŁ {numer}: {tytul}")
    print(SEPARATOR)
    try:
        importlib.import_module(nazwa_pliku)
        return True
    except Exception:
        print(f"\n[BŁĄD] Wyjątek w module '{nazwa_pliku}':")
        traceback.print_exc()
        return False


def main():
    # Pobierz numery modułów z argumentów wiersza poleceń
    if len(sys.argv) > 1:
        try:
            wybrane = {int(a) for a in sys.argv[1:]}
        except ValueError:
            print("Podaj numery modułów jako liczby całkowite, np.: python main.py 1 3 5")
            sys.exit(1)
    else:
        wybrane = set(range(1, len(MODULY) + 1))

    print(SEPARATOR)
    print("  PROJEKT: Podstawy Pythona")
    print(f"  Moduły do uruchomienia: {sorted(wybrane)}")
    print(SEPARATOR)

    sukces = 0
    bledy  = 0

    for idx, (plik, tytul) in enumerate(MODULY, start=1):
        if idx in wybrane:
            ok = uruchom_modul(idx, plik, tytul)
            if ok:
                sukces += 1
            else:
                bledy += 1

    print(f"\n{SEPARATOR}")
    print(f"  Podsumowanie: {sukces} sukces / {bledy} błąd(y)")
    print(SEPARATOR)


if __name__ == "__main__":
    main()
