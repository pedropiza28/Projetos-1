contagem_idade = contagem_homem = contagem_mulher20 =0
while True:
    idade = int(input('Qual é a idade da pessoa em questão? '))
    if idade >= 18:
        contagem_idade = contagem_idade + 1
    sexo = str(input('Qual é o sexo da pessoa em questão? [M/F] ')).strip().upper()[0]
    if sexo == 'M':
        contagem_homem = contagem_homem + 1
    if sexo == 'F' and idade < 20:
        contagem_mulher20 = contagem_mulher20 +1
    continuar = str(input('Quer cadastrar mais pessoas? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
print(f'{contagem_idade} maiores de idade foram cadastrados')
print(f'{contagem_homem} homens foram cadastrados!')
print(f'{contagem_mulher20} mulheres com menos de 20 anos foram cadastradas!')