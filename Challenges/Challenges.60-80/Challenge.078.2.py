menor = 0
maior = 0
posmenor = 0
posmaior = 0
n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))
n3 = int(input('Digite outro valor: '))
n4 = int(input('Digite outro valor: '))
n5 = int(input('Digite outro valor: '))
lista = [n1, n2, n3, n4, n5]
for posição, valor in enumerate(lista):
    if valor == lista[0]:
        menor = valor
        maior = valor
        posmenor = posição
        posmaior = posição
    else:
        if valor < menor:
            menor = valor
            posmenor = posição
        if valor > maior:
            maior = valor
            posmaior = posição
print(f'O maior valor digitado foi {maior}, na posição {posmaior+1} e o menor foi {menor}, na posição {posmenor+1} ')