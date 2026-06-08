n1 = float(input('Type in any number: '))
n2 = float(input('Type in any number: '))
if n2 > n1:
    print(f'{n2} is the greatest')
elif n2 < n1:
    print(f'{n1} is the greatest')
elif n2 == n1:
    print('They are equally great')