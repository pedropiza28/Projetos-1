length = float(input('Whats the length of your wall in meters? '))
height = float(input('Whats the height of your wall in meters? '))
print(f'According to the values given, the area of your wall is {length*height}m^2', end='. Based on this information,')
print(f'It would take {(length*height)/2} litters of paint to get the work done!')
price_per_litter=5
print(f'So, if you were to buy all the paint needed you would spend R$ {price_per_litter*(length*height)/2}. ', end=' ')
print(f'Fortunately Its your lucky day, we will give you a 5% discount on your purchase, which means you will pay only {0.95*price_per_litter*(length*height)/2}! ')