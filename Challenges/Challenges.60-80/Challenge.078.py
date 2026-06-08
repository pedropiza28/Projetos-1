maior = 0
menor = 0
posmaior = 0
posmenor = 0
contagem = 0
n1 = int(input('Digite o valor para a posição 0: '))
n2 = int(input('Digite o valor para a posição 1: '))
n3 = int(input('Digite o valor para a posição 2: '))
n4 = int(input('Digite o valor para a posição 3: '))
n5 = int(input('Digite o valor para a posição 4: '))
tupla = (n1, n2, n3, n4, n5)
for posição, valor in enumerate(tupla):
    if posição == 0:
        maior = n1
        menor = n2
        posmaior = posição
        posmenor = posição
    else:
        if valor > maior:
            maior = valor
            posmaior = posição
        if valor < menor:
            menor = valor
            posmenor = posição
print(f'O maior valor é {maior} e está na posição {posmaior}')
print(f'O menor valor é {menor} e está na posição {posmenor}')
