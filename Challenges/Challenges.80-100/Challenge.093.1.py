escalação = []
jogador = {}
while True:
    jogador['nome'] = str(input('Nome do jogador: '))
    jogador['jogos'] = int(input('Quantidade de jogos na temporada: '))
    jogador['gols']= int(input(f'Gols marcados por {jogador["nome"]} na temporada: '))
    jogador['assistências'] = int(input(f'Assistências contabilizadas por {jogador["nome"]} na temporada: '))

    escalação.append(jogador.copy())
    jogador.clear()

    pergunta = str(input('Quer adicionar mais jogadores? [S/N] ')).strip().upper()[0]
    if pergunta in 'N':
        break
consulta = str(input('O banco de dados está montado. Você quer consultar as estatísticas de qual jogador?: '))
for jogador in escalação:
    if consulta == jogador['nome']:
        for k, v in jogador.items():
            print(f'{k}: {v}')

