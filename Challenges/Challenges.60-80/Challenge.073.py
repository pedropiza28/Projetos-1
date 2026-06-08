import time
times = 'Flamengo', 'Cruzeiro', 'Palmeiras', 'Bahia', 'Botafogo','Mirassol', 'São Paulo', 'Fluminense', 'Bragantino', 'Atlético-MG', 'Ceará', 'Corinthians', 'Grêmio', 'Internacional', 'Santos','Vasco', 'Vitória', 'Juventude', 'Fortaleza', 'Sport'
print('Olá, sou o assitente virtual de acompanhamento do Brasileirão Betano!')
time.sleep(0.3)
print('Qual das informações a seguir você procura?')
time.sleep(0.3)
print('-> Os 5 primeiros colocados [1]')
time.sleep(0.3)
print('-> Os 4 que estão em zona de rebaixamento [2]')
time.sleep(0.3)
print('-> Lista dos times em ordem alfabetica [3]')
time.sleep(0.3)
print('-> Posição do Flamengo [4]')
time.sleep(0.3)
resposta = int(input('Digite o número que corresponde a opção escolhida: '))
time.sleep(0.5)
if resposta == 1:
    print(f'Os 5 primeiros colocados do Brasileirão são, em ordem, {times[0:5]}')
if resposta == 2:
    print(f'Os 4 que estão em zona de rebaixamento do Brasileirão são, em ordem, {times[:15:-1]}')
if resposta == 3:
    print(f'A lista dos times disputando, em ordem alfabética, é: {sorted(times)} ')
if resposta == 4:
    print(f'A posição do flamengo é o {times.index('Flamengo') +1}o lugar!')
