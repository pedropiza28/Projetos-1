import random
menor = maior = 0
n1 = random.randint(1, 100)
n2 = random.randint(1, 100)
n3 = random.randint(1, 100)
n4 = random.randint(1, 100)
n5 = random.randint(1, 100)
tupla =(n1, n2, n3, n4, n5)
print(f'Pensei em 5 númeors aleatórios de 1 a 100: {tupla}')
for c in range(0, 5):
    if c == 0:
        menor = tupla[0]
        maior = tupla[0]
    else:
        if tupla[c] < menor:
            menor = tupla[c]
        if tupla[c] > maior:
            maior = tupla[c]
print(maior)
print(menor)