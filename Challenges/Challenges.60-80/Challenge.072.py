contagem = 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'
while True:
    n = int(input('Escolha um número de 1 a 20: '))
    if n < 20 or n > 0:
        break
    print('Número inválido! Tente novamente.')
print(f'Esse número em inglês, por extenso, se diz "{contagem[n]}"')
