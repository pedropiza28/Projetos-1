dict = {}

dict['nome']=str(input('Digite o nome: '))

datan = int(input('Digite o ano de nascimento: '))
dict['idade'] = (2026 - datan)
dict['aposentar'] = 60 - dict['idade']

dict['carteira']=int(input('Digite o carteira de trabalho (se não tiver uma digite 0): '))

if dict['carteira']!=0:
    dict['anoc'] = int(input('Digite o ano de contratação: '))
    dict['salário']=int(input('Digite o salário: '))

    print('-='*30)
    print(dict)
    for k, v in dict.items():
        #esse items é o enumerate dos dicionários, transforma o dicionário em pares
        #ao invés de ser o valor e sua posição é o valor e seu índice
        print(f'{k}: {v}')
    for k in dict:
        print(f'{k}: {dict[k]}')


