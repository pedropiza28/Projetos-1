c = 0
n = int(input('Qual o primeiro termo da PA?: '))
soma = 0
r = int(input('Qual a razão da PA?: '))
print('Os 10 primeiros termos são:')
while c != 10:
    if c ==10:
        break
    c = c + 1
    if c == 1:
        print(n)
    else:
        n = n + r
        print(n)

