from uteis import moeda
numero = int(input('Digite um número: '))
print(f'O dobro dele é {moeda.dobro(numero)}')
print(f'A metade dele é {moeda.metade(numero)}')
fator = (input(f'Qual fator percentual você deseja que seja operado nele?: '))
if '%' in fator:
    print(f'Aumentando {fator} de {numero}, temos {moeda.aumentar(numero, fator)}')
    print(f'Diminuindo {fator} de {numero}, temos {moeda.diminuir(numero, fator)}')
else:
    print(f'Aumentando {fator}% de {numero}, temos {moeda.aumentar(numero, fator)}')
    print(f'Aumentando {fator}% de {numero}, temos {moeda.diminuir(numero, fator)}')
