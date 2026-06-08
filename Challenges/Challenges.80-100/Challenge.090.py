alunos = {}
lista = []
while True:
    alunos['nome'] = str(input('Nome do aluno: '))
    alunos['nota'] = float(input('Nota: '))
    if alunos['nota'] >= 5:
      alunos['situacao'] = 'Aprovado'
    else:
      alunos['situacao'] = 'Reprovado'
    lista.append(alunos.copy())
    pergunta = str(input('Quer adicionar mais alunos? [S/N] ')).strip().upper()[0]
    if pergunta == 'N':
        break
for aluno in lista:
#assim não tem que usar repetiçaõ com len, só vai direto no tamanho da lista
    for indice, valor in aluno.items():
    #assim só pega os valores
        print(f'{indice}: {valor}')
    print('-='*30)
