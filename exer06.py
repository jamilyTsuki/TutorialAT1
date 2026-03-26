frase = input("Digite uma frase: ")

a = 0
e = 0
i = 0
o = 0
u = 0

for letra in frase:
    if letra in "aA":
        a += 1
    if letra in "eE":
        e += 1
    if letra in "iI":
        i += 1
    if letra in "oO":
        o += 1
    if letra in "uU":
        u += 1

total = a + e + i + o + u

print("Total de vogais:", total)
print("a:", a)
print("e:", e)
print("i:", i)
print("o:", o)
print("u:", u)