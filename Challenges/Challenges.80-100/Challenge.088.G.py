import random
pergunta = int(input('Quantos jogos você quer que eu sorteie?: '))
for jogo in range(0, pergunta):
    lista = []
    for termo in range(0,6):
        lista.append(random.randint(0,60))
    print(f'Jogo {jogo+1}: {lista}')
    lista.clear()
