def ficha(jogador, gols):
    if jogador == '':
        jogador = '<Desconhecido>'
    if gols is None:
        gols = 0
    print('-'*30)
    print(f' O jogador {jogador} fez {gols} gols')
    print('-'*30)

nome = (str(input('Qual o nome do jogador?: ')))
entrada_gols = input(f'Quantos gols {nome} marcou?: ')

artilharia = int(entrada_gols) if entrada_gols != '' else None

ficha(nome, artilharia)