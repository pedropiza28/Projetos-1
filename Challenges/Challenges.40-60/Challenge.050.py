soma = 0
for c in range(1,7):
    n = int(input('Type in any number: '))
    if n % 2 == 0:
        soma = soma + n
print(f'the addition of the even numbers is: {soma}')