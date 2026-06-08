pessoas = {'nome':'gustavo','sexo':'M','idade':22}
#print(f'O {pessoas["nome"]} tem {pessoas["idade"]} anos')
#print(pessoas.keys())
#print(pessoas.values())
#print(pessoas.items())
del pessoas['sexo']
pessoas['nome'] = 'Leandro'
#for k in pessoas.keys():
    #para cada um dos índices (keys - chaves)
#    print(f'{k} = {pessoas[k]}')
#pessoa[k] quer dizer cada item da lista pessoas na posição de cada índice
#brasil = []
#estado1 = {'uf':'Rio de Janeiro','sigla':'RJ'}
#estado2 = {'uf':'São Paulo','sigla':'SP'}
#brasil.append(estado1)
#brasil.append(estado2)

estado = dict()
brasil = list()
for c in range(0, 3):
    estado['uf'] = str(input('Unidade Federativa: '))
    estado['sigla'] = str(input('Sigla do Estado: '))
    brasil.append(estado.copy())
#tem que colocar cópia, senão conecta um no outro, mas no dicionário não pode usar ":"
for estado in brasil:
#pra cada (termo) estado na lista (brasil)
    for indice, valor in estado.items():
    #pra cada posição (indice) e cada valor em cada item {indice}
        print(f'O campo {indice} tem o valor {valor}')