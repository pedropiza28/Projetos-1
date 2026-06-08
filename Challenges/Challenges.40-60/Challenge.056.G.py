soma = 0
soma2 = 0
velho = ''
for p in range (1,5):
    nome = str(input(f'Digite seu nome: '))
    idade = int(input(f'Digite sua idade: '))
    sexo = str(input(f'Digite seu sexo: '))
    soma = soma + idade
    if sexo == 'M' or sexo == 'm' or sexo == 'Masculino':
        if p == 1:
            soma2 = idade
            velho = nome
        else:
            if idade > soma2:
                soma2 = idade
                velho = nome

print(f'A média das idades é {soma/4}')
print(f'O homem mais velho tem {soma2} anos')
print(f'O homem mais velho se chama {velho}.')

