n = contagem = soma = 0
while n != 999:
    n = int(input('Digite um número: '))
    if n == 999:
        break
    soma = soma + n
    contagem = contagem + 1
print(f'Quantidade de números: {contagem}')
print(f'Soma: {soma}')