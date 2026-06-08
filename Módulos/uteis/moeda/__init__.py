def diminuir(n, p, formatar = False):
    if formatar:
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n - n*p)
        a = 'R$' + str(f'{a:.2f}')
        return a
    else:
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n - n*p)
        return a


def aumentar(n, p, formatar = False):
    if formatar:
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n*(1+p))
        a = 'R$' + str(f'{a:.2f}')
        return a
    else:
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n*(1+p))
        return a


def dobro(num, formatar = False):
    if formatar:
        a = num * 2
        a = 'R$' + str(f'{a:.2f}')
        return a
    else:
        a = num * 2
        return a


def metade(num, formatar = False):
    if formatar:
        a = ( num / 2)
        a = 'R$' + str(f'{a:.2f}')
        return a
    else:
        a = num / 2
        return a


def cambio(n):
    a = 'R$'+ str(f'{n:.2f}')
    return a


def resumo(n,p,f=False):
    print('-'*50)
    print('OPERAÇÕES'.center(50))
    print('-'*50)
    print('Valor:'.center(25),end='')
    print(str('R$' + str(f'{n:.2f}')).center(25))
    if f:
        #dobro
        a = n * 2
        a = 'R$' + str(f'{a:.2f}')
        print('Dobro:'.center(25),end='')
        print(str(a).center(25))
        #metade
        a = (n / 2)
        a = 'R$' + str(f'{a:.2f}')
        print('Metade:'.center(25), end='')
        print(str(a).center(25))
        #aumentar
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n*(1+p))
        a = 'R$' + str(f'{a:.2f}')
        print(f'Aumentando {p*100}%:'.center(25), end='')
        print(a.center(25))
        #diminuir
            #aqui não precisa arrumar o "p", porque ele já foi arrumado na ação de aumentar
        a = (n - n*p)
        a = 'R$' + str(f'{a:.2f}')
        print(f'Diminuindo {p * 100}%:'.center(25), end='')
        print(a.center(25))
    else:
        #dobro
        a = n * 2
        print('Dobro:'.center(25), end='')
        print(str(a).center(25))
        #metade
        a = n / 2
        print('Metade:'.center(25), end='')
        print(str(a).center(25))
        #aumentar
        if p .isnumeric():
            p = int(p)
            p = p/100
        else:
            p = p.replace('%','')
            p = int(p)
            p = p/100
        a = (n*(1+p))
        print(f'Aumentando {p * 100}%:'.center(25), end='')
        print(str(a).center(25))
        #diminuir
            # aqui não precisa arrumar o "p", porque ele já foi arrumado na ação de aumentar
        a = (n - n*p)
        print(f'Diminuindo {p * 100}%:'.center(25), end='')
        print(str(a).center(25))
    print('-'*50)
