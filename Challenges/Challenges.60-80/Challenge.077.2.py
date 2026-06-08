tupla = (
    "abacaxi",
    "janela",
    "oceano",
    "computador",
    "montanha",
    "relógio",
    "girassol",
    "tempestade"
)
for palavra in tupla:
    print(f'a palavra "{palavra.upper()}" tem as vogais: ', end='')
#toda string é uma tupla feita de letras
    for letra in palavra:
        if letra in 'aeiou':
            print(letra, end=', ')
    print('.')
