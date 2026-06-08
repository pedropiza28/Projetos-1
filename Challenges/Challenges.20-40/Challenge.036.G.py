question1 = str(input('Hello, I am your AI financial assistant from your bank! I heard you are looking into purchasing property, is that right? '))
if question1 == 'yes' or 'Yes':
    house = float(input('Whats the value (in USD) of the house you intend to buy? '))
    salary = float(input('What is your monthly salary (in USD)? '))
    time = float(input('In how much time (in months) do you intend to pay for the house? '))
    monthly_installment = house/time
    if monthly_installment > 1.1*(0.3*salary):
        print('Your income is not enough to receive credit from the bank')
    else:
        print('You will have to pay a monthly installment of {:.2f} USD'.format(monthly_installment))
else:
    question2 = str(input('Can i help you with something else then?'))
    if question2 == 'yes' or 'Yes':
        print('Sorry, I can only help you with purchases related to property for now.')
    else:
        print('Ok, so my job is done here!')