from math import sqrt
Cathetus1 = float(input('Insert the value of the first cathetus of your triangle: '))
Cathetus2 = float(input('Insert the value of the second cathetus of your triangle: '))
hypotenuse = sqrt((Cathetus1**2) + (Cathetus2**2))
print(f'The value of the hypotenuse of the triangle in question is worth {hypotenuse}.')
