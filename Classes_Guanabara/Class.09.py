import random
frase = 'Curso em Vídeo Python'
print(frase.upper().count('o'))
print(len(frase.strip()))
print(frase.replace('Python', 'Android'))
print(frase[0])
print('Vídeo' in frase)
print(frase.find('Curso'))
print(frase.find('curso'))
print(frase.split())
divided = (frase.split())
print(divided[2][3])
random.shuffle(divided)
print(divided)