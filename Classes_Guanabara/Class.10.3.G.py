n1 = float(input('What was your first grade? '))
n2 = float(input('What was your second grade? '))
m = (n1+n2)/2
n3 = 18-(n1+n2)
print('Your grade is {:.1f}'.format(m))
if m >=6:
    print('You are succeeding in this subject')
else:
    if n3 < 10:
        print('You are failing this subject',end=', ')
        print(f'you must score {n3} or above on the next test to succeed!')
    elif n3 == 10:
        print('You must score a perfect 10 on the next test to succeed!')
    else:
        print('Your grades were too low, you cant succeed anymore in this subject')