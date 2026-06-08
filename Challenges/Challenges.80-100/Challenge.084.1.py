totp = contador = maiorpeso = menorpeso = 0
lista = list()
galera = list()
while True:
    nome = str(input('Nome: '))
    galera.append(nome)
    peso = int(input('Peso: '))
    galera.append(peso)
    lista.append(galera[:])
    galera.clear()
    totp = totp + 1
    contador = contador + 1
    if contador == 1:
        maiorpeso = peso
        menorpeso = peso
        leve = nome
        pesado = nome
        contador = contador + 1
    else:
        if peso > maiorpeso:
            maiorpeso = peso
            pesado = nome
        if peso < menorpeso:
            menorpeso = peso
            leve = nome
    pergunta = str(input('Quer adicionar mais pessoas? [S/N]: ')).strip().upper()[0]
    if pergunta == 'N':
        break
print(f'a-) o total de pessoas cadastradas foi de: {totp}')
print(f'b-) O mais pesado da lista é {pesado}')
print(f'c-) O mais leve da lista é {leve}')

