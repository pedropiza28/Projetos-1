name = str(input('What is your name? ')).strip()
divided = name.split()
print('Your first name is: {} '.format(divided[0]))
print('Your last name is: {} '.format(divided[-1]))