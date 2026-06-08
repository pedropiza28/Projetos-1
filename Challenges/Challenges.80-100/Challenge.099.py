numeros = []

def maior(*num):
    biggest = 0
    print('-=' * 50)
    for n in num:
        if n == 0:
            n = biggest
        else:
            if n > biggest:
                biggest = n
    print(f'O maior valor é {biggest}')
    print('-=' * 50)

quantidade = int(input('Com quantos termos você quer trabalhar? '))
for i in range(quantidade):
    termo = int(input(f'Termo {i+1}: '))
    numeros.append(termo)

maior(*numeros)
#Pra conseguir ir adicionando os termos que quero em num, tinha que ir montando uma lista porque a tupla não é mutável
    #o que significa que não aceitaria meu append
#Entretanto, diferente da tupla, a lista é tratada como um úncio parâmetro, então usamos * para desempactorar os valores da lista