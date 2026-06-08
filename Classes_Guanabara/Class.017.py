import time
num = [2,5,9,1]
num[2] = 3
num.append(7)
num.sort(reverse=True)
num.insert(2,0)
num.pop(2)
#print(num)
#print(f'esse número tem {len(num)} elementos')
valores = []
for cont in range(0, 5):
    valores.append(int(input('Digite um valor: ')))
valores.sort()
for posição, valor in enumerate(valores):
    print(f'na posição {posição+1} encontrei o valor {valor}!')
    time.sleep(0.3)
print('Cheguei ao final da lista')