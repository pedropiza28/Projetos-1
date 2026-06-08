from datetime import date
total_maior = 0
total_menor = 0
for person in range(1,8):
    year_born = int(input(f'On what year was person {person} born?: '))
    age = date.today().year - year_born
    if age >= 18:
        total_maior = total_maior +1
    else:
        total_menor = total_menor +1
print(f'The amount of people over age is: {total_maior}')
print(f'The amount of people under age is: {total_menor}')