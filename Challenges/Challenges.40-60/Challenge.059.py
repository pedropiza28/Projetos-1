import time
n1 = float(input('Digite o primeiro valor: '))
n2 = float(input('Digite o segundo valor: '))
print('As operações possíveis são:')
time.sleep(0.3)
print('[1] Soma')
time.sleep(0.3)
print('[2] Subtração')
time.sleep(0.3)
print('[3] Multiplicação',)
time.sleep(0.3)
print('[4] Divisao')
time.sleep(0.3)
operacao = str(input('Qual será a operação?: '))
if operacao == '1':
    print(f'O resultado é {n1 + n2}')
elif operacao == '2':
    print(f'O resultado é {n1 - n2}')
elif operacao == '3':
    print(f'O resultado é {n1 * n2}')
elif operacao == '4':
    print(f'O resultado é {n1 / n2}')