list = []
listpar = []
listimpar = []
for c in range (0,7):
    n = int(input('Digite um valor: '))
    if n%2 == 0:
        listpar.append(n)
    else:
        listimpar.append(n)
listpar.sort()
listimpar.sort()
list.append(listpar[:])
list.append(listimpar[:])
print(list)