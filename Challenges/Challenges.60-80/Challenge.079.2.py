lista = []
while True:
    valor = int(input('Digite um valor para ser introduzido à lista: '))
    if valor in lista:
        print('Esse valor já está na lista, portanto não será adicionado.')
    if valor not in lista:
        lista.append(valor)
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
lista.sort()
print(f' Os valores presentes na lista, em ordem crescente {lista}.')