from math import sqrt, floor
n = int(input('Insert your number: '))
sr = sqrt(n)
print('The square root of {} is worth {:.2f}'.format(n, floor(sr)))