lista1 = []
while True:
    lista2 = []
    aluno = str(input("Digite o nome do aluno: "))
    lista2.append(aluno)
    nota1 = int(input("Digite a primeira nota: "))
    nota2 = int(input("Digite a segunda nota: "))
    media = (nota1 + nota2) / 2
    lista2.append(media)
    lista1.append(lista2[:])
    lista2.clear()
    pergunta = str(input("Deseja adicionar mais alunos? [S/N]: ")).strip().upper()
    if pergunta == "N":
        break
print('-='*30)
print('Nome    Média')
print('-'*30)
for aluno in lista1:
#esse "aluno" na lista 1 já representa cada uma das listas dentro da lista1, é um termo e os termos da lista 1 são outras listas
    print(f'{aluno[0]}        {aluno[1]}')