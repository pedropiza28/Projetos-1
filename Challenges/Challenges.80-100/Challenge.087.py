somapar = 0
soma3 = 0
maior2 = 0
matriz = [[0,0,0],[0,0,0],[0,0,0]]
for l in range(0,3):
    for c in range(0,3):
        matriz[l][c] = int(input(f'digite um valor para [{l},{c}]: '))
        if matriz[l][c] % 2 == 0:
            somapar += matriz[l][c]
        if c == 2:
            soma3 += matriz[l][c]
        if l == 1:
            if c == 0:
                maior2 = matriz[l][c]
            else:
                if matriz[l][c] > maior2:
                    maior2 = matriz[l][c]
for l in range(0,3):
    for c in range(0,3):
        print(f'[{matriz[l][c]}]', end='')
    print()
print(f'soma dos valores pares = {somapar}')
print(f'soma dos valores da terceira coluna = {soma3}')
print(f'maior valor da linha 2 = {maior2}')