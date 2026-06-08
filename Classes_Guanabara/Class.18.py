teste = list()
teste.append('Gustavo')
teste.append(40)
galera = list()
galera.append(teste[:])
teste[0] = 'maria'
teste[1] = 22
galera.append(teste[:])
#print(galera)


galera1 = [['Joao',19],['Ana',33],['Joaquim',13],['Maria',45]]
#for p in galera2:
#    print(f'{p[0]} tem {p[1]} anos')
totmaior = totalmenor = 0
galera2 = list()
dados = list()
for c in range(0,5):
    dados.append(str(input('Nome: ')))
    dados.append(int(input('Idade: ')))
    galera.append(dados[:])
    dados.clear()
#esse programa enche a lista dados, joga pra dentro da lista maior, galera2, já organizado
#e depois deleta o que tinha em dados pra fazer denovo
for p in galera:
    if p[1] >= 18:
        print(f'{p[0]} é maior de idade')
        totmaior += 1
    else:
        print(f'{p[0]} é menor de idade')
        totalmenor += 1
print(f'Temos {totmaior} maiores de idade e {totalmenor} menores de idade')