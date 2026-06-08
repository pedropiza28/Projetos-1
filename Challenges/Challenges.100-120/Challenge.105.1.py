def notas(*num,sit=False):
    print(f'Quantidade de alunos: {len(num)}')
    maior =0
    menor =10
    soma =0
    for c in num:
        if c > maior:
            maior = c
        elif c < menor:
            menor = c
        soma = c + soma
    media = soma/len(num)
    print(f'Maior: {maior}')
    print(f'Menor: {menor}')
    print(f'Média: {media}')
    if sit:
        if media >= 7:
            print('Situação: Boa')
        if 7 > media >= 5:
            print('Situação: Razoável')
        if 5 > media >= 5:
            print('Situação: Ruim')

resp = notas(5,7,9,9,6, sit=True)
print(resp)