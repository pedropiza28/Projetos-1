import time
print('Which of the following would you like to purchase?')
time.sleep(2.5)
choice = str(input('HB20, Dodge Ram, Honda Fit, Jetta, Civic, Velar: '))
if choice == 'HB20':
    price = 110000
elif choice == 'Dodge Ram':
    price = 300000
elif choice == 'Honda Fit':
    price = 60000
elif choice == 'Jetta':
    price = 250000
elif choice == 'Civic':
    price = 265000
elif choice == 'Velar':
    price = 770000
time.sleep(0.5)
payment = str(input('Would you like to pay the full price right now or would you like to pay in installments? '))
if payment == 'full price' or payment == 'I would like to pay the full price' or payment == 'Full price':
    full_price = str(input('Would you like to pay in cash or by card? '))
    if full_price == 'cash' or full_price == 'Cash' or full_price == 'I would like to pay in cash':
        print(f'If thats the case, the price would be {price}$, but youll get a 10% discount, so you shall pay {price*0.9}$!')
    elif full_price == 'card' or full_price == 'Card' or full_price == 'I would like to pay by card':
        print(f'If thats the case, the price would be {price}$, but youll get a 5% discount, so shall pay {price*0.95}$!')
elif payment == 'installments' or payment == 'Installments' or payment == 'I would like to pay in installments':
    installments = str(input('Would you like to pay it in two or three installments? '))
    if installments == 'two' or installments == 'Two' or installments == 'I would like to pay in two or three installments' or installments == '2':
        print(f'If thats the case, you get no discount, so shall pay {price}$! {price/2} in each installment.')
    elif installments == 'three' or installments == 'Three' or installments == 'I would like to pay in three' or installments == '3':
        print(f'If thats the case, the price would be {price}$, but a compound interest rate of 5% will be applied to your parcels.')
        time.sleep(3)
        print(f'So you shall pay, in total, {price*(1.05**3):.2f}$! ')
        time.sleep(2)
        print(f'The first parcel is worth ${(price/3)*1.05:.2f}, the second ${(price/3)*(1.05**2):.2f}, and the third {(price/3)*(1.05**3):.2f} ')
        time.sleep(2.5)
final_question = str(input('Would you like to continue? '))
if final_question == 'yes' or final_question == 'Yes':
    print('Great! Make the indicated transactions on time to the key "535.543.128-35" to complete the purchase!.')
else:
    print('Then press ctrl + F5 to restart the program.')