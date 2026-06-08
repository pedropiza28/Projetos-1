name = str(input('Whats your name? '))
if name == 'Gustavo':
    print('What a pretty name!')
elif name == 'Pedro' or name == 'Maria' or name == 'Paulo':
    print('You have a relatively ordinary name in Brazil')
elif name in 'Ana Cláudia Jéssica Juliana':
    print('What a beautiful feminine name')
else:
    print('You have a pretty lame name!')
print(f'I wish you a good day {name}')