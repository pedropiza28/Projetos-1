import random
contagem = 0
while True:
    choice1 = str(input('Você quer par ou ímpar? [I/P]: ')).strip().upper()
    choice2 = int(input('Escolha um valor de 1 a 10. Par ou Ímpar!: '))
    n = random.randint(1,10)
    print(f'Eu escolho {n}!')
    if choice1 == 'P':
        if (n+choice2) % 2 == 0:
            contagem = contagem + 1
        if (n+choice2) % 2 != 0:
            break
    if choice1 == 'I':
        if (n+choice2) % 2 == 0:
            break
        if (n+choice2) % 2 != 0:
            contagem = contagem + 1
print(f'Você perdeu, mas venceu um total de {contagem} vezes consecutivas!')

