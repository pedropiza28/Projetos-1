inicio = str(input('Digite sua expressão, caso hajam parênteses este programa irá checar se eles foram devidamente utilizados: '))
if '(' or ')' in inicio:
    if inicio.count('(') == inicio.count(')'):
        print('Os parênteses foram devidamente utilizados!')
    else:
        print('Os parênteses não foram devidamente utilizados!')
else:
    print('Parece estar tudo certo com a sua expressão!')