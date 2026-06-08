lista = []
n = int(input('Quantos valores deve ter sua lista?: '))
for c in range(0, n):
    if c ==0:
        valor = int(input('Digite um valor: '))
        lista.append(valor)
    else:
        valor = int(input('Digite um valor: '))
        if valor not in lista:
            lista.append(valor)
lista.sort()
print(f'Os valores presentes na lista, em ordem crescente, são: {lista}')