n1 = int(input('Digite um valor '))
n2 = int(input('Digite outro valor '))
a = n1+n2
s = n1-n2
m = n1*n2
d = n1/n2
e = n1**n2
print(f'a soma vale {a}', end=' e ')
print(f'a diferença vale {s}')
print(f'a multiplicação vale {m}', end=', ')
print(f'a divisão vale {d}', end=' e ')
print(f'a exponenciação vale {e}')
print('Resumindo, a soma vale {}, a diferença vale {}, \na multiplicação vale {}, a divisão vale {:.3f} e a exponenciação vale {}'.format(a, s, m, d, e ))

