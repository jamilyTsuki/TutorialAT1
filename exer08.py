import  random
numero_secreto = random.randint(1,100)
tentativas=0
dica=0

while dica!= numero_secreto:
    dica= int(input("Tente adivinhar o número de (1 a 100):"))
    tentativas+=1

    if dica< numero_secreto:
        print("O número é maior")
    elif dica > numero_secreto:
        print("O número é menor")

        print("Parabéns você acertou ")
    print("Tentativas:", tentativas)