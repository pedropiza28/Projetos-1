income = float(input('Enter your income: '))
if income > 1250:
    print(f'You will have a 10% raise, which means your new income is {income*1.1}')
else:
    print(f'You will have a 15% raise, which means your new income is {income*1.15}')