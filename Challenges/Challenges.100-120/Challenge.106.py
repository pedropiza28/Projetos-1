while True:
    print('\033[47m-=\033[m'*30)
    print('\033[32mSISTEMA DE AJUDA HELP\033[m')
    print('\033[47m-=\033[m'*30)
    pergunta = str(input('\033[34mFunção ou biblioteca: \033[m'))
    help(pergunta)