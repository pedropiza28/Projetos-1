multiplicacao = 1
n = int(input('Type in any whole number: '))
for c in range(2, n + 1,):
    multiplicacao = multiplicacao * c
print(f'O valor do cálculo fatorial deste número é {multiplicacao}.')