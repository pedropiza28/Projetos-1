def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] = lst[pos] * 2
        pos += 1


valores =[6,3,4,1,2,8]
dobra(valores)
#igual outras funções de antes, ele vai refazer a lista, mas não da pra printar direto
    #deixa ele refazer e depois printa os novos valores
#aqui como valores está posicionado em lst (ou seja, dentro de valores, ele sofre o efeito de dobra)
print(valores)

#bem legal isso aqui
def soma(*num):
    soma = 0
    for n in num:
        soma = soma + n
    print(soma)


soma(5,2)
soma(2,9,4)