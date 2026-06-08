grupo = []
pessoa = {}
mulheres = []
velhos = []

while True:
    pessoa['nome'] = str(input('Nome: '))
    pessoa['sexo'] = str(input('Sexo [M/F]: ')).upper().strip()[0]
    pessoa['idade'] = int(input('Idade: '))

    grupo.append(pessoa.copy())
    pessoa.clear()

    pergunta = str(input('Quer adicionar mais pessoas? [S/N]: ')).upper().strip()[0]
    if pergunta == 'N':
        break

print(f'a-) Número de pessoas: {len(grupo)}')

soma = 0
for termo in grupo:
    soma = soma + termo['idade']
media = soma / len(grupo)

print(f'b-) A média de idade das pessoas é {media} anos')

for termo in grupo:
    if termo['sexo'] == 'F':
        mulheres.append(termo['nome'])

print(f'c-) As mulheres listadas são: {mulheres}')

for termo in grupo:
    if termo['idade'] > media:
        velhos.append(termo['nome'])

print(f'd-) As pessoas de idade acima da média são: {velhos}')


