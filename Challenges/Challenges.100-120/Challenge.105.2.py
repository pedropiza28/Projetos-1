def notas(*n,sit=False):
    sala = dict()
    sala['Tamanho da sala'] = len(n)
    sala['Maior nota'] = max(n)
    sala['Menor nota'] = min(n)
    sala['Média'] = sum(n)/len(n)
    if sit:
        if sala['Média'] >= 7:
            sala['Situação'] = 'Boa'
        if 5 <= sala['Média'] < 7:
            sala['Situação'] = 'Razoável'
        if sala['Média'] < 5:
            sala['Situação'] = 'Ruim'
    return sala

resp = notas(5,7,9,9,6, sit=True)
print(resp)
