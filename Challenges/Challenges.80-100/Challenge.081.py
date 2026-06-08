lista = []
while True:
    n = int(input('Digite um numero: '))
    lista.append(n)
    resposta = str(input('Quer continuar? [S/N] ')).strip().upper()
    if resposta == 'N':
        break
print(f'Essa lista tem {len(lista)} elementos')
lista.sort(reverse=True)
print(f'A lista em ordem decrescente é: {lista}')
if 5 in lista:
    print('O valor 5 está na lista')