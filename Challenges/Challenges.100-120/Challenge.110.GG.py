from utilidadesCeV import moeda
numero = (int(input('Diga qualquer número: ')))
porcentagem = (input('Por qual valor percentual ele deve ser afetado?: '))
formatar = (str(input('Quer que ele seja formatado como moeda? [S/N] '))).strip().upper()
if formatar == 'S':
    resposta = True
else:
    resposta = False
moeda.resumo(numero, porcentagem,resposta)

