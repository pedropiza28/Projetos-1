year = int(input('Pick any year: '))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print('That year is a leap year.')
        else:
            print('That year is \033[31mnot\033[m a leap year.')
    else:
        print('That year is a leap year.')
else:
    print('That year is \033[31mnot\033[m a leap year.')