n1 = float(input('Type in your first number: '))
n2 = float(input('Type in your second number: '))
n3 = float(input('Type in your third number: '))
if n1 > n2 and n1 > n3:
    print(f'{n1} is the greatest number')
elif n2 > n1 and n2 > n3:
    print(f'{n2} is the greatest number')
elif n3 > n1 and n3 > n2:
    print(f'{n3} is the greatest number')
if n1 < n2 and n1 < n3:
    print(f'{n1} is the smallest number')
elif n2 < n1 and n2 < n3:
    print(f'{n2} is the smallest number')
elif n3 < n1 and n3 < n2:
    print(f'{n3} is the smallest number')