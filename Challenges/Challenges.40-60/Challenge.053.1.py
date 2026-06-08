frase = str(input('Digite uma frase: ')).strip().upper().replace(' ','')
if frase[::-1] == frase:
    print('Essa palavra é um palindromo')
else:
    print('essa palavra não é um palindromo')
print(frase[::-1])