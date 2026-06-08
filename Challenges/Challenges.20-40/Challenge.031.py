d = float(input('What is the distance of the trip you intend to go through in kilometers? '))
if d < 200:
    print(f'The ticket will cost you {d*0.5} R$')
else:
    print(f'The ticket will cost you {d*0.45} R$')
