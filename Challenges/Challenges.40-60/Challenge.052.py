n = int(input('Enter a number: '))
vezes = 0
for c in range(1,n+1):
    if n % c ==0:
        vezes = vezes + 1
if vezes == 2:
    print('esse número é primo')
else:
    print('esse número não é primo')

