import time
p1 = str(input('Digite uma palavra: '))
p2 = str(input('Digite uma palavra: '))
p3 = str(input('Digite uma palavra: '))
p4 = str(input('Digite uma palavra: '))
p5 = str(input('Digite uma palavra: '))
tupla = (p1, p2,p3,p4,p5)
for palavra in tupla:
    time.sleep(0.5)
    print('-'*50)
    print(f'Na palavra {palavra} se encontram: ')
    if 'a' in palavra:
        n = palavra.count('a')
        print(f'{n} A')
    if 'e' in palavra:
        n = palavra.count('e')
        print(f'{n} E')
    if 'i' in palavra:
        n = palavra.count('i')
        print(f'{n} I')
    if 'o' in palavra:
        n = palavra.count('o')
        print(f'{n} O')
    if 'u' in palavra:
        n = palavra.count('u')
        print(f'{n} U')
print('-'*50)