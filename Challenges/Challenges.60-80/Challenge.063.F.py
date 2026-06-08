n = int(input('Quantos termos de Fibonacci voce deseja revelar?: '))
t1 = 0
t2 = 1
print(f'{t1} -> {t2}',end='')
cont = 3
while cont <= n:
    cont = cont +1
    t3 = t1 + t2
    print(f' -> {t3}',end='')
    t1 = t2
    t2 = t3
print(' -> FIM')
print(f'O termo de número {n} da sequência de fibonacci é {t3}')