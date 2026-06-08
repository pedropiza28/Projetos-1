def voto(ano):
    conta = 2026 - pergunta
    if conta < 16:
        print('Voto negado')
    if 16 <= conta < 18:
        print('Voto opcional')
    if conta >= 18:
        print('Voto obrigatório')

pergunta = int(input('Qual seu ano de nascimento?: '))
voto(pergunta)