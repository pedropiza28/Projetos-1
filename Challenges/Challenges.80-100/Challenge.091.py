import random

maiorp = 0
maiorj =''
list = []
jogador = {}

for c in range(0,4):
    jogador['nome'] = 'jogador ' + str(c+1)
    jogador['pontuação'] = random.randint(0,6)

    list.append(jogador.copy())

    if c == 0:
        maiorp = jogador['pontuação']
        maiorj = jogador['nome']
    else:
        if jogador['pontuação'] > maiorp:
            maiorp = jogador['pontuação']
            maiorj = jogador['nome']

print('Valores sorteados')

for c in range(0,4):
    print(f'O {list[c]["nome"]} tirou {list[c]["pontuação"]}.')

print('-' * 40)

print(f'A maior pontuação foi de {maiorp}, do jogador {maiorj} ')