city = input('What is your city of origin? ')
divided = city.title().split()
first_word = divided[0]
print(f"The name of your city begins with Santo: {'Santo' in first_word}")