from utilidadesCeV import moeda

numero = int(input('Digite um número: '))
pergunta = (str(input('Quer aplicar formatação cambial às respostas? [S/N]: ')).strip().upper())
if pergunta == 'S':
    formatar = True
else:
    formatar = False

print(f'O dobro dele é {moeda.dobro(numero, formatar)}')
print(f'A metade dele é {moeda.metade(numero, formatar)}')

fator = (input(f'Qual fator percentual você deseja que seja operado nele?: '))
if '%' in fator:
    print(f'Aumentando {fator} de {numero}, temos {moeda.aumentar(numero, fator,formatar)}')
    print(f'Diminuindo {fator} de {numero}, temos {moeda.diminuir(numero, fator,formatar)}')
else:
    print(f'Aumentando {fator}% de {numero}, temos {moeda.aumentar(numero, fator, formatar)}')
    print(f'Aumentando {fator}% de {numero}, temos {moeda.diminuir(numero, fator, formatar)}')