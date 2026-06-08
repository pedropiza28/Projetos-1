numeros = []

import random

def sorteia(n):
    print('-='*30)
    for c in range(0,5):
        numeros.append(random.randint(1,101))
    print(f'Sorteamos uma lista com 5 valores de 1 a 100: {numeros}')
    print('')


def somapar(*n):
    print('-='*30)
    soma = 0
    for valor in numeros:
        if valor % 2 == 0:
            soma = soma+ valor
    print(f'A soma dos valores pares dessa lista é {soma}')
    print('')
    print('-='*30)
sorteia(numeros)
somapar(numeros)