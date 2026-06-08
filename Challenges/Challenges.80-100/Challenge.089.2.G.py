ficha = []
while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2)/2
    ficha.append([nome,[nota1, nota2],media])
    #ele joga todas as informações de todos os usuários dentro da mesma lista
    #o que impede que elas se misturem é que ele às adiciona já dentro de uma lista
    #logo, as informações de cada usário ficam na mesma lista porém separadas em listas individuais
    pergunta1 = str(input('Quer continuar? [S/N]')).upper().strip()[0]
    if pergunta1 == 'N':
        break
print(ficha)
#colocar todas as informações do usuário em uma mesma lista, caso haja mais de um elemento
#em uma mesma categoria crie uma lista a parte para eles dentro da lista principal
print('=-'*30)
print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-'*26)
for i, a in enumerate(ficha):
#i é a posição, e a é o valor
#é assim que relaciona os objetos da lista
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f} ')
    #a é o valor, mas por ser uma lista, tem vários valores
while True:
    print('-'*30)
    pergunta2 = int(input('Mostrar nota de qual aluno? (999 interrompe): '))
    if pergunta2 == 999:
        print('Finalizando...')
        break
    if pergunta2 <= len(ficha) - 1:
        print(f'As notas do aluno {ficha[pergunta2][0]} são: {ficha[pergunta2][1]}')