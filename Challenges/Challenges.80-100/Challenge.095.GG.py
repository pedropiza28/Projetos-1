import time

escalação =[]
jogador = {}

while True:
    soma = 0
    gols_sequência = []
    jogador['nome'] = str(input('Nome do Jogador: '))
    jogador['partidas'] = int(input(f'Quantas partidas {jogador["nome"]} jogou?: '))

    for c in range(jogador['partidas']):
        gols = int(input(f'Quantos gols na partida {c+1}?: '))
        soma = soma + gols
        gols_sequência.append(gols)

    jogador['sequência']= gols_sequência
    jogador['soma'] = soma

    escalação.append(jogador.copy())

    pergunta = str(input('Quer adicionar mais jogadores? [S/N]: ')).strip().upper()[0]
    if pergunta in 'N':
        break
print()
print()
print()
print()
print('Segue a tabela com os dados fornecidos: ')
time.sleep(1)

print('-='*30)
time.sleep(1)
print('cod', end='')
print(f'{"nome":>6}',end='')
print(f'{"gols":>20}',end='')
print(f'{"total":>24}')
print('-'*60)

cod = 1
for jogador in escalação:
    print(cod, end='')
    cod += 1
    time.sleep(0.5)
    print(f"{jogador['nome']:>10}",end='')
    time.sleep(0.5)
    print(f"{str(jogador['sequência']):>20}",end='')
    time.sleep(0.5)
    print(f"{jogador['soma']:>21}")
    time.sleep(0.5)
    print('-'*60)
    time.sleep(0.5)
