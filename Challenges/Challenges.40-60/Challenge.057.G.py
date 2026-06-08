sexo = str(input('digite seu sexo: '))
if sexo == 'M' or sexo == 'F':
    if sexo == 'M':
        print('Ok. Belo pinto!')
    elif sexo == 'F':
        print('Ok. Belos peitos!')
else:
    sexo = str(input('Só recebemos respostas no formato [M/F], tente denovo, qual é o seu sexo?: '))
    while sexo != 'M' and sexo != 'F':
            sexo = str(input('Só recebemos respostas no formato [M/F], tente denovo, qual é o seu sexo?: '))
    else:
        if sexo == 'M':
            print('Ok. Belos pinto!')
        elif sexo == 'F':
            print('Ok. Belos peitos!')