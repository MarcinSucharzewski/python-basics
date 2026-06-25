# ============================================================
#  MODUŁ 6 – Klasy i programowanie obiektowe (OOP)
# ============================================================

# ── PODSTAWOWA KLASA ─────────────────────────────────────

class Zwierze:
    """Klasa bazowa reprezentująca zwierzę."""

    # Atrybut klasowy – wspólny dla wszystkich instancji
    krolstwo = "Animalia"

    def __init__(self, nazwa, wiek):
        # Atrybuty instancji
        self.nazwa = nazwa
        self.wiek  = wiek

    def __str__(self):
        """Reprezentacja czytelna dla człowieka."""
        return f"{self.nazwa} ({self.wiek} lat)"

    def __repr__(self):
        """Reprezentacja dla programisty."""
        return f"Zwierze(nazwa={self.nazwa!r}, wiek={self.wiek})"

    def opis(self):
        return f"Jestem {self.nazwa}, mam {self.wiek} lat."

    def odglos(self):
        raise NotImplementedError("Podklasa musi zaimplementować odglos()")


# ── DZIEDZICZENIE ─────────────────────────────────────────

class Pies(Zwierze):
    """Pies – podklasa Zwierze."""

    def __init__(self, nazwa, wiek, rasa):
        super().__init__(nazwa, wiek)   # wywołanie __init__ klasy bazowej
        self.rasa = rasa

    def __str__(self):
        return f"{super().__str__()} – {self.rasa}"

    def odglos(self):
        return "Hau hau!"

    def aportuj(self, przedmiot):
        return f"{self.nazwa} przynosi {przedmiot}!"


class Kot(Zwierze):
    """Kot – podklasa Zwierze."""

    def __init__(self, nazwa, wiek, dlugosc_sierci="krotka"):
        super().__init__(nazwa, wiek)
        self.dlugosc_sierci = dlugosc_sierci

    def odglos(self):
        return "Miau!"

    def przed(self):
        return f"{self.nazwa} przędzie... mrrrr"


# ── POLIMORFIZM ──────────────────────────────────────────

print("=" * 50)
print("KLASY I DZIEDZICZENIE")
print("=" * 50)

pies = Pies("Rex", 3, "Labrador")
kot  = Kot("Whiskers", 5, "długa")

print(f"\nObiekty:")
print(f"  {pies}")
print(f"  {kot}")

print(f"\nPolimorfizm – odgłosy:")
for zwierze in [pies, kot]:
    print(f"  {zwierze.nazwa}: {zwierze.odglos()}")

print(f"\nAtrybuty klasowe:")
print(f"  Pies.krolstwo = {Pies.krolstwo}")
print(f"  pies.krolstwo = {pies.krolstwo}")

print(f"\nSpecjalne metody:")
print(f"  str(pies)  -> {str(pies)}")
print(f"  repr(pies) -> {repr(pies)}")

print(f"\nMetody specyficzne:")
print(f"  {pies.aportuj('piłkę')}")
print(f"  {kot.przed()}")

# ── SPRAWDZANIE TYPÓW ─────────────────────────────────────

print(f"\nSprawdzanie typów:")
print(f"  isinstance(pies, Pies)    = {isinstance(pies, Pies)}")
print(f"  isinstance(pies, Zwierze) = {isinstance(pies, Zwierze)}")
print(f"  issubclass(Pies, Zwierze) = {issubclass(Pies, Zwierze)}")


# ── ENKAPSULACJA (prywatne / chronione) ───────────────────

class KontoBankowe:
    """Demonstruje enkapsulację."""

    def __init__(self, wlasciciel, saldo_poczatkowe=0):
        self.wlasciciel = wlasciciel
        self._historia   = []           # chroniony (konwencja _)
        self.__saldo     = saldo_poczatkowe   # prywatny (name mangling)

    @property
    def saldo(self):
        """Getter – dostęp tylko do odczytu."""
        return self.__saldo

    def wplac(self, kwota):
        if kwota <= 0:
            raise ValueError("Kwota wpłaty musi być dodatnia")
        self.__saldo += kwota
        self._historia.append(f"+{kwota:.2f}")

    def wyplac(self, kwota):
        if kwota <= 0:
            raise ValueError("Kwota wypłaty musi być dodatnia")
        if kwota > self.__saldo:
            raise ValueError("Niewystarczające środki")
        self.__saldo -= kwota
        self._historia.append(f"-{kwota:.2f}")

    def __str__(self):
        return f"Konto [{self.wlasciciel}]: {self.__saldo:.2f} PLN"

    def historia(self):
        return " | ".join(self._historia) if self._historia else "brak"


print("\n" + "=" * 50)
print("ENKAPSULACJA")
print("=" * 50)

konto = KontoBankowe("Jan Kowalski", 1000)
konto.wplac(500)
konto.wyplac(200)
konto.wplac(300)

print(f"\n{konto}")
print(f"Historia: {konto.historia()}")
print(f"Saldo (property): {konto.saldo}")


# ── METODY KLASOWE I STATYCZNE ───────────────────────────

class Temperatura:
    """Demonstruje @classmethod i @staticmethod."""

    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def z_fahrenheita(cls, f):
        """Alternatywny konstruktor."""
        return cls((f - 32) * 5 / 9)

    @classmethod
    def z_kelvina(cls, k):
        return cls(k - 273.15)

    @staticmethod
    def czy_wrzenie(celsius):
        """Nie potrzebuje dostępu do instancji ani klasy."""
        return celsius >= 100

    def __str__(self):
        return (f"{self.celsius:.2f}°C  "
                f"= {self.celsius * 9/5 + 32:.2f}°F  "
                f"= {self.celsius + 273.15:.2f} K")


print("\n" + "=" * 50)
print("METODY KLASOWE I STATYCZNE")
print("=" * 50)

t1 = Temperatura(100)
t2 = Temperatura.z_fahrenheita(212)
t3 = Temperatura.z_kelvina(373.15)

print(f"\nt1 = {t1}")
print(f"t2 = {t2}")
print(f"t3 = {t3}")
print(f"\nCzy 100°C wrze? {Temperatura.czy_wrzenie(100)}")
print(f"Czy 50°C wrze?  {Temperatura.czy_wrzenie(50)}")


# ── KLASY DANYCH (dataclass) ──────────────────────────────

from dataclasses import dataclass, field

@dataclass
class Produkt:
    nazwa:  str
    cena:   float
    ilosc:  int = 1
    tagi:   list = field(default_factory=list)

    @property
    def wartosc(self):
        return self.cena * self.ilosc

    def __post_init__(self):
        if self.cena < 0:
            raise ValueError("Cena nie może być ujemna")


print("\n" + "=" * 50)
print("DATACLASS")
print("=" * 50)

p1 = Produkt("Laptop", 3499.99, 2, ["elektronika", "praca"])
p2 = Produkt("Mysz", 89.90)

print(f"\n{p1}")
print(f"{p2}")
print(f"\np1.wartosc = {p1.wartosc:.2f} PLN")
