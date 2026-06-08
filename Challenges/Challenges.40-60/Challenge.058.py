import random
contagem = 1
n = random.randint(1,10)
chute = int(input('estou pensando em um número de 1 a 10, tente adivinhá-lo: '))
while chute != n:
    if chute == n:
        break
    chute = int(input('Errou, tente novamente: '))
    contagem += 1
print(f'Você acertou com um total de {contagem} vezes! Meu número era {n}. ')
