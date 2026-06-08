tot18 = 0
totM = 0
totF20 = 0
while True:
    idade = int(input('Digite a idade da pessoa em questão: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Qual é o sexo da pessoa em questão? [M/F] ')).strip().upper()[0]
    if idade >= 18:
        tot18 = tot18 + 1
    if sexo == 'M':
        totM = totM + 1
    if sexo == 'F' and idade < 20:
        totF20 = totF20 + 1
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print(f'{tot18} maiores de 18 anos')
print(f'{totM} homens cadastrados')
print(f'{totF20} mulheres com menos de 20 anos cadastradas')
print('acabou')