import math
deltaS = float(input('What distance did the car travel in kilometers? '))
t = float(input('Under what period of time in hours? '))
v = deltaS/t
difference = math.sqrt((v - 80)**2)
if v <= 80:
    print(f'This car musnt get a ticket,he was moving at {v} km/h on average, which is {difference} km/h under the speed limit.')
else:
    print(f'This car must get a ticket, he was moving at {v} km/h on average, which is  {difference} km/h above the speed limit.')

