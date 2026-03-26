N = int(input("Digite a quantidade de números: "))
if N > 0:
    numeros = []
    for i in range(N):
        num = float(input("Digite um número: "))
        numeros.append(num)
    maior = max(numeros)
    menor = min(numeros)
    media = sum(numeros) / N
    print("Maior:", maior)
    print("Menor:", menor)
    print("Média:", media)
else:
    print("N deve ser maior que 0.")