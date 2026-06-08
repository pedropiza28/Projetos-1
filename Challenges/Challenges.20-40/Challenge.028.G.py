import random
n = ('1 2 3 4 5')
divided = n.split()
picked = int(random.choice(divided))
guess = int(input('Im thinking of a number from 1 to 5, try to guess it: '))
if guess == picked:
    print('You guessed the number!')
else:
    print(f'you failed miserably dumbass! My number was {picked}',end=', ')
    if guess > picked:
        print('\033[31mYou guessed too high!')
    else:
        print('\033[34mYou guessed too low!')