for c in range(1,10):
    print(c)
print('FIM')

c = 1
while c < 10:
    print(c)
    c = c + 1
print('FIM')

r = 'S'
while r == 'S':
    r = str(input('Quer continuar? [S/N] ')).upper()
print('FIM')

n = 1
while n != 0:
    n = int(input('Digite um numero: '))

c = 0
while c < 3:
    nome = input('Digite um nome: ')
    if nome != 'pedro':
        c = c + 1
    else:
        print('FIM')
print('done')