def fatorial(n,show=False):
    if show == True:
        for c in range(n, 0, -1):
            if c != 1:
                print(f"{c} x ", end='')
            if c == 1:
                print(f"{c} ", end='')

        print('= ', end='')
    f = 1
    for i in range(n,0,-1):
        f *= i
    return f


pergunta=(int(input('Número: ')))
mostrar = bool(input('Quer mostrar a conta feita? (se não, clique enter) '))
print(fatorial(pergunta, mostrar))