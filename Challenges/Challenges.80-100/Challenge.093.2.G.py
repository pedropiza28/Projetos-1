jogador = {}
listgols = []
dictgols = {}

jogador['nome'] = str(input('Nome do Jogador: '))
partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? : '))

for c in range(0, partidas):
    golsp = int(input(f'Quantos gols na {jogador["nome"]} marcou na partida {c+1}? : '))
    if c == 0:
        jogador['gols'] = golsp
        listgols.append(golsp)
        dictgols[c+1] = golsp
    else:
        jogador['gols'] = jogador['gols'] + golsp
        listgols.append(golsp)
        dictgols[c+1] = golsp

print('-='*30)

for k, v in jogador.items():
    print(f'{k}: {v}')

print(f'Sequência de gols: {listgols}')

for k, v in dictgols.items():
    print(f'=> Na partida {k}, fez {v} gols')
