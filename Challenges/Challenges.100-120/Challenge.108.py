from utilidadesCeV import moeda

numero = int(input('Digite um número: '))
print(f'O dobro dele é {moeda.cambio(moeda.dobro(numero))}')
print(f'A metade dele é {moeda.cambio(moeda.metade(numero))}')
fator = (input(f'Qual fator percentual você deseja que seja operado nele?: '))
if '%' in fator:
    print(f'Aumentando {fator} de {moeda.cambio(numero)}, temos {moeda.cambio(moeda.aumentar(numero, fator))}')
    print(f'Diminuindo {fator} de {moeda.cambio(numero)}, temos {moeda.cambio(moeda.diminuir(numero, fator))}')
else:
    print(f'Aumentando {fator}% de {moeda.cambio(numero)}, temos {moeda.cambio(moeda.aumentar(numero, fator))}')
    print(f'Aumentando {fator}% de {moeda.cambio(numero)}, temos {moeda.cambio(moeda.diminuir(numero, fator))}')
