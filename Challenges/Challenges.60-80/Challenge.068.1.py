import random
c = 0
while True:
    a = random.randint(1,2)
    escolha = str(input('par ou ímpar! '))
    if escolha == 'par' and a == 1:
        break
    if escolha == 'par' and a == 2:
        c = c +1
    if escolha == 'ímpar' and a == 1:
        c = c + 1
    if escolha == 'ímpar' and a == 2:
        break
print(f'Você perdeu, mas ganhou um total de {c} vezes seguidas!')


