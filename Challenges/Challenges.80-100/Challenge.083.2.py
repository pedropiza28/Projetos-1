expr = str(input('Digite a expressão: '))
#Todo string é uma lista
pilha =[]
#vai usar essa outra lista para "acumular" todos os parênteses que encontrar
for simbolo in expr:
#Também da para fazer assim, não precisa de contador.
#Para cada símbolo na expressão repita isso:
    if simbolo == '(':
        pilha.append('(')
    elif simbolo == ')':
        if len(pilha) > 0:
#sinal de que a pilha não está vazia
            pilha.pop()
#remove o último elemento
        else:
            pilha.append(')')
            break
#Dessa maneira, o programa checa se a pilha abre parentese e joga este numa lista a parte
#em seguida checa se há um parentese fechando. Se não houver um parentese aberto antes...
    #len(pilha) > 0 checa se já há algo na pilha.
#... O parentese está fechando algo que não foi aberto, dessa forma, adiciona esse parentese fechando e quebra (break)
#Caso o parentese esteja fechando corretamente, ele não é adicionado e simplismente remove o que estava abrindo
#Assim, caso a lista termine vazia, os parenteses foram devidamente usados
#Se não, eles não foram devidamente usados
if len(pilha) == 0:
    print('Os parenteses estão devidamente utilizados!')
else:
    print('Os parenteses não estão devidamente utilizados!')