l1 = float(input('Whats the size of the first straight line? '))
l2 = float(input('Whats the size of the second straight line? '))
l3 = float(input('Whats the size of the third straight line? '))
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print('These lines can form a triangle!')
else:
    print('These lines cannot form a triangle!')