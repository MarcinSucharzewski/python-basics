# ============================================================
#  MODUŁ 2 – Operatory i wyrażenia
# ============================================================

print("=== Operatory arytmetyczne ===")
a, b = 17, 5
print(f"a={a}, b={b}")
print(f"  dodawanie:      a + b  = {a + b}")
print(f"  odejmowanie:    a - b  = {a - b}")
print(f"  mnożenie:       a * b  = {a * b}")
print(f"  dzielenie:      a / b  = {a / b}")       # zawsze float
print(f"  dzielenie całk: a // b = {a // b}")      # floor division
print(f"  reszta (modulo):a % b  = {a % b}")
print(f"  potęgowanie:    a ** b = {a ** b}")

print("\n=== Operatory porównania ===")
x, y = 10, 20
print(f"x={x}, y={y}")
print(f"  x == y  -> {x == y}")
print(f"  x != y  -> {x != y}")
print(f"  x <  y  -> {x < y}")
print(f"  x >  y  -> {x > y}")
print(f"  x <= y  -> {x <= y}")
print(f"  x >= y  -> {x >= y}")

print("\n=== Operatory logiczne ===")
print(f"  True  and False = {True and False}")
print(f"  True  or  False = {True or False}")
print(f"  not   True      = {not True}")

# krótkie spięcie (short-circuit)
lista = [1, 2, 3]
if lista and lista[0] > 0:
    print("  Krótkie spięcie AND: lista niepusta i pierwszy element > 0")

print("\n=== Operatory przypisania ===")
n = 10
print(f"  n = {n}")
n += 5;  print(f"  n += 5  -> {n}")
n -= 3;  print(f"  n -= 3  -> {n}")
n *= 2;  print(f"  n *= 2  -> {n}")
n //= 4; print(f"  n //= 4 -> {n}")
n **= 3; print(f"  n **= 3 -> {n}")
n %= 10; print(f"  n %%= 10 -> {n}")

print("\n=== Operatory bitowe ===")
p, q = 0b1010, 0b1100   # 10 i 12
print(f"  p = {p:04b} ({p}),  q = {q:04b} ({q})")
print(f"  p &  q = {p & q:04b} ({p & q})")   # AND
print(f"  p |  q = {p | q:04b} ({p | q})")   # OR
print(f"  p ^  q = {p ^ q:04b} ({p ^ q})")   # XOR
print(f"  ~p     = {~p}")                     # NOT
print(f"  p << 1 = {p << 1:04b} ({p << 1})")  # przesuniecie lewo
print(f"  p >> 1 = {p >> 1:04b} ({p >> 1})")  # przesuniecie prawo

print("\n=== Operator tożsamości i przynależności ===")
lista1 = [1, 2, 3]
lista2 = lista1
lista3 = [1, 2, 3]
print(f"  lista1 is lista2 -> {lista1 is lista2}")   # True – ten sam obiekt
print(f"  lista1 is lista3 -> {lista1 is lista3}")   # False – inne obiekty
print(f"  lista1 == lista3 -> {lista1 == lista3}")   # True – ta sama wartość
print(f"  2 in  lista1     -> {2 in lista1}")
print(f"  9 not in lista1  -> {9 not in lista1}")

print("\n=== Pierwszeństwo operatorów (od najwyższego) ===")
wynik = 2 + 3 * 4 ** 2 / 8 - 1
print(f"  2 + 3 * 4 ** 2 / 8 - 1 = {wynik}")
# Kolejność: ** -> * / // % -> + -
