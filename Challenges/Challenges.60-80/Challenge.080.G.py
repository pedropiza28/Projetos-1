lista = []
for c in range(0,5):
    n = int(input('Digite um numero: '))
    if c == 0 or n > lista[-1]:
#append sempre joga o termo pra última posição, então funciona igual pro 1o e pro último termo
        lista.append(n)
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                break
            pos = pos + 1
#while pos < len(lista) seguido de pos = pos + 1 faz com que essa repetição percorra
#todas as posições da lista, até encontrar uma posição em que n <= ao objeto da lista na
# posição em questão (lista[pos]). Nessa hora, ele insere o valor em n nessa posição
print(f'Os valores digitados, em ordem, foram {lista}')
