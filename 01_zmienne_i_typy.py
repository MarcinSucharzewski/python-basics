# ============================================================
#  MODUŁ 1 – Zmienne i typy danych
# ============================================================

# --- Typy liczbowe ---
liczba_calkowita = 42          # int
liczba_zmiennoprzecinkowa = 3.14  # float
liczba_zespolona = 2 + 3j      # complex

print("=== Typy liczbowe ===")
print(f"int:     {liczba_calkowita}   -> typ: {type(liczba_calkowita)}")
print(f"float:   {liczba_zmiennoprzecinkowa} -> typ: {type(liczba_zmiennoprzecinkowa)}")
print(f"complex: {liczba_zespolona}  -> typ: {type(liczba_zespolona)}")

# --- Typ tekstowy ---
imie = "Python"
wieloliniowy = """To jest
tekst
wieloliniowy."""

print("\n=== Łańcuchy znaków ===")
print(f"str: {imie}  -> typ: {type(imie)}")
print(f"len('{imie}') = {len(imie)}")
print(f"Wieloliniowy:\n{wieloliniowy}")

# --- Typ logiczny ---
prawda = True
falsz = False

print("\n=== Wartości logiczne ===")
print(f"bool: {prawda}, {falsz}  -> typ: {type(prawda)}")
print(f"True + True = {True + True}")   # bool dziedziczy po int

# --- Brak wartości ---
nic = None
print("\n=== None ===")
print(f"None: {nic}  -> typ: {type(nic)}")

# --- Konwersja typów (casting) ---
print("\n=== Konwersja typów ===")
tekst_liczba = "123"
print(f"str -> int:   int('{tekst_liczba}') = {int(tekst_liczba)}")
print(f"int -> float: float(42)  = {float(42)}")
print(f"float -> int: int(3.99)  = {int(3.99)}  (obcięcie, nie zaokrąglenie!)")
print(f"int -> str:   str(100)   = '{str(100)}'")
print(f"int -> bool:  bool(0)={bool(0)}, bool(5)={bool(5)}")

# --- Wielokrotne przypisanie i zamiana ---
print("\n=== Przypisania ===")
a = b = c = 10
print(f"a = b = c = 10  ->  a={a}, b={b}, c={c}")

x, y = 1, 2
print(f"Przed zamianą: x={x}, y={y}")
x, y = y, x
print(f"Po zamianie:   x={x}, y={y}")

# --- Stałe (konwencja: WIELKIE_LITERY) ---
PI = 3.141592653589793
GRAWITACJA = 9.81
print(f"\nStałe: PI={PI}, g={GRAWITACJA}")
