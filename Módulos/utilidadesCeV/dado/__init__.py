def resumo2():
    while True:
        valor = input('Digite o preço: R$')
        if valor == '':
            print('\033[31mValor vazio. Invalido!\033[m')
            continue
        if valor.isnumeric() == False:
            print('\033[31mValor não monetário. Invalido!\033[m')
            continue
        if valor.isnumeric():
            valor = float(valor)
            break
    porcentagem = (input('Por qual valor percentual ele deve ser afetado?: '))
    formatar = (str(input('Quer que ele seja formatado como moeda? [S/N] '))).strip().upper()
    if formatar == 'S':
        resposta = True
    else:
        resposta = False
    print('-' * 50)
    print('OPERAÇÕES'.center(50))
    print('-' * 50)
    print('Valor:'.center(25), end='')
    print(str('R$' + str(f'{valor:.2f}')).center(25))
    if resposta:
        # dobro
        a = valor * 2
        a = 'R$' + str(f'{a:.2f}')
        print('Dobro:'.center(25), end='')
        print(str(a).center(25))
        # metade
        a = (valor / 2)
        a = 'R$' + str(f'{a:.2f}')
        print('Metade:'.center(25), end='')
        print(str(a).center(25))
        # aumentar
        if porcentagem.isnumeric():
            porcentagem = int(porcentagem)
            porcentagem = porcentagem / 100
        else:
            porcentagem = porcentagem.replace('%', '')
            porcentagem = int(porcentagem)
            porcentagem = porcentagem / 100
        a = (valor * (1 + porcentagem))
        a = 'R$' + str(f'{a:.2f}')
        print(f'Aumentando {porcentagem * 100}%:'.center(25), end='')
        print(a.center(25))
        # diminuir
        a = (valor - valor * porcentagem)
        a = 'R$' + str(f'{a:.2f}')
        print(f'Diminuindo {porcentagem * 100}%:'.center(25), end='')
        print(a.center(25))
    else:
        # dobro
        a = valor * 2
        print('Dobro:'.center(25), end='')
        print(str(a).center(25))
        # metade
        a = valor / 2
        print('Metade:'.center(25), end='')
        print(str(a).center(25))
        # aumentar
        if porcentagem.isnumeric():
            porcentagem = int(porcentagem)
            porcentagem = porcentagem / 100
        else:
            porcentagem = porcentagem.replace('%', '')
            porcentagem = int(porcentagem)
            porcentagem = porcentagem / 100
        a = (valor * (1 + porcentagem))
        print(f'Aumentando {porcentagem * 100}%:'.center(25), end='')
        print(str(a).center(25))
        # diminuir
        a = (valor - valor * porcentagem)
        print(f'Diminuindo {porcentagem * 100}%:'.center(25), end='')
        print(str(a).center(25))
    print('-' * 50)