lista = []
while True:
    n = int(input('Digite um numero: '))
    lista.append(n)
    pergunta = str(input('Deseja continuar? [S/N]: ')).strip().upper()
    if pergunta == 'N':
        break
listapar = []
listaimpar = []
pos = 0
for c in range (0,len(lista)-1):
    if lista[pos]%2 == 0:
        listapar.append(lista[pos])
    else:
        listaimpar.append(lista[pos])
    pos += 1
#Mesma coisa do ex 80, usa um contador de posição pra ir checando cada valor da lista
print(listapar)
print(listaimpar)
print(lista)