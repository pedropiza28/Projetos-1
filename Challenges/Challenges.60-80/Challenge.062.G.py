import time
c=0
n = int(input('Qual o primeiro termo da PA?: '))
soma = 0
r = int(input('Qual a razão da PA?: '))
print('Os 10 primeiros termos são:')
while c != 10:
    if c ==10:
        break
    c = c + 1
    if c == 1:
        time.sleep(0.3)
        print(n)
    else:
        time.sleep(0.3)
        n = n + r
        print(n)

mais = int(input('Voce quer que sejam mostradas mais quantos termos?: '))
while mais != 0:
    for p in range (1, mais + 1):
         n = n + r
         print(n)
    mais = int(input('Voce quer que sejam mostradas mais quantos termos?: '))
