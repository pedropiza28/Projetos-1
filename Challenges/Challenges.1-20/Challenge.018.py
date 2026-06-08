from math import sin, cos, tan, radians
angle = float(input('Insert the value of your angle in degrees: '))
angle_rad = radians(angle)
sign = sin(angle_rad)
cossign = cos(angle_rad)
tangent = tan(angle_rad)
print(f'The senus of your angle is worth {sign}, the cosenus {cossign}, and tangent {tangent} ')
