contagem = 0
n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))
n3 = int(input('Digite outro valor: '))
n4 = int(input('Digite outro valor: '))
tupla = (n1, n2, n3, n4)
print(f'O número 9 apareceu um total de {tupla.count(9)} vez')
if 3 in tupla:
    print(f'O primeiro 3 foi digitado na posição {tupla.index(3) + 1}')
else:
    print('O número 3 não é um valor desta lista')
for c in tupla:
    if c % 2 == 0:
        contagem = contagem + 1
print(f'O número de valores pares é {contagem}')
