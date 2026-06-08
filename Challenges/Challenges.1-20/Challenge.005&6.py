import math

n = int(input('Insert any number: '))
print('The number that comes before it is {}'.format(n-1), end=', ')
print('The number that comes after it is {}'.format(n+1), end=', ')
print('The number worth twice as yours is {}'.format(n*2), end=', ')
print('The number worth three times as yours is {}'.format(n*3))
print('The square root of your number is worth {}'.format(math.sqrt(n)))
