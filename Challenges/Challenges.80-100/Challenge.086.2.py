matriz = [[0,0,0],[0,0,0],[0,0,0]]
#assim não precisa usar append
#já que é uma lista os valores são mutáveis
for l in range(0,3):
    for c in range(0,3):
        matriz[l][c] = int(input(f'digite um valor para [{l},{c}]: '))
#lista[x][y] quer dizer o elemento y da lista x.
#matriz[l][c] quer dizer o elento da coluna c na linha l
    #a cada repetição do menor for, troca a coluna (começando na linha 1)
    #a cada repetição do maior for, troca a linha, aí preenche toda a linha indo de coluna em coluna
for l in range(0,3):
    for c in range(0,3):
#os primeiros for foram para preencher a matriz, esses dois agora para o display organizado da estrutura
        print(f'[{matriz[l][c]}]',end='')
#agora vai printar tudo organizado, em ordem, porém em uma linha só
    print()
#usando esse print sem nada ele quebra a linha e manda para próxima
    #ele tá inserido só no for das linhas, então quando a repetição das colunas acabar, que dura 3, já passa para próxima linha
