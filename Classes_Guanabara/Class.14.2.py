n=1
soma_par = 0
soma_impar = 0
while n != 0:
    n = int(input('digite um número: '))
    if n ==0:
        break
    elif n % 2 == 0:
        soma_par += 1
    elif n % 2 != 0:
        soma_impar += 1
print('Fim')
print(f'Você digitou {soma_par} números pares')
print(f'Você digitou {soma_impar} números impares')