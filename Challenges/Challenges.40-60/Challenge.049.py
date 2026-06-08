import time
n = int(input('Input any whole number: '))
print(f'the multiplication table for {n} is:')
time.sleep(0.5)
for c in range(1,11):
    m = n*c
    time.sleep(0.5)
    print(m)