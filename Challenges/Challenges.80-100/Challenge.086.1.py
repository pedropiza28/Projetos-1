lista1 = []
lista2 = []
lista3 = []
listas = [lista1,lista2, lista3]
for d in range(0,3):
    for c in range(0,3):
        valor = int(input(f'digite um valor para a posição [{d},{c}]: '))
        listas[d].append(valor)
print(lista1)
print(lista2)
print(lista3)