import time

def contador(a,b,c):
    print('-='*30)
    print(f'Contagem de {a} até {b-1} de {c} em {c}')
    for n in range(a,b,c):
        print(n,end=' ')
        time.sleep(0.3)
    print('')


contador(1,11,1)

contador(10,-1,-2)

começo = int(input('Agora é personalizado, qual voce quer que seja o começo da sequência? '))
fim = int(input('Onde ela deve terminar? '))
passo = int(input('A qual passo? Ou seja, de quanto em quanto deve ser contado? '))
contador(começo,fim+1,passo)