import random
options = ('rock', 'paper', 'scissors')
choice = str(input('Lets play rock paper scissors? Rock, paper, scissors shoot!!! '))
answer = random.choice(options)
print(f'I chose {answer}!')
if choice == answer:
    print('So its a \033[34mtie\033[m.')
elif choice == 'rock' and answer == 'paper':
    print('So you \033[31mlost\033[m!!! HAHAHAHAHAHAHAHAH')
elif choice == 'rock' and answer == 'scissors':
    print('So you \033[32mwin\033[m!')
elif choice == 'paper' and answer == 'rock':
    print('So you \033[32mwin\033[m!')
elif choice == 'paper' and answer == 'scissors':
    print('So you \033[31mlost\033[m!!! HAHAHAHAHAHAHAHAH')
elif choice == 'scissors' and answer == 'rock':
    print('So you \033[31mlost\033[m!!! HAHAHAHAHAHAHAHAH')
elif choice == 'scissors' and answer == 'paper':
    print('So you \033[32mwin\033[m!')