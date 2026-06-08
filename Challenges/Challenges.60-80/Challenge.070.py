soma = mais_1000 = menor = cont = 0
barato = ' '
while True:
    nome = str(input('Nome do produto: '))
    preco = float(input('preço do produto: '))
    cont = cont + 1
    soma = soma + preco
    if preco > 1000:
        mais_1000 = mais_1000 + 1
    if cont == 1:
        menor = preco
        barato = nome
    else:
        if preco < menor:
            menor = preco
            barato = nome
    continuar = str(input('Continuar? [S/N]: ')).strip().upper()[0]
    if continuar == 'N':
        break
print(f'{mais_1000} mais caros que 1000')
print(f'total gasto = {soma}')
print(f'{nome} é o produto mais barato')
print(f'O produto mais barato foi "{barato}"')