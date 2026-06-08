def leiaint(n):
    if n.isnumeric():
        print(f"Você digitou o valor {n}")
    else:
        print('Esse valor não é numérico')

numero = input('Digite um número: ')
leiaint(numero)