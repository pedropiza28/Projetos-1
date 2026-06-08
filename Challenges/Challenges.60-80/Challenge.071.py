saque = int(input('Quanto dinheiro voce quer sacar? '))
nota50 = saque // 50
resto1 = saque % 50
nota20 = resto1 // 20
resto2 = resto1 % 20
nota10 = resto2 // 10
resto3 = resto2 % 10
nota1 = resto3
if nota50 > 0:
    print(f'{nota50} notas de 50')
if nota20 > 0:
    print(f'{nota20} notas de 20')
if nota10 > 0:
    print(f'{nota10} notas de 10')
if nota1 > 0:
    print(f'{nota1} notas de 1')