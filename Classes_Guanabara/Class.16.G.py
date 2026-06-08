lanche = ('Hamburguer', 'Suco', 'Pizza', 'Pudim')

#não precisa de posição
for comida in lanche:
    print(f'eu vou comer {comida}')

#se precisar de posição pode usar range...
for cont in range(0, len(lanche)):
    print(f'eu vou comer {lanche[cont]} na posição {cont}')

#ou enumerate
for posicao, comida in enumerate(lanche):
    print(f'vou comer {comida} na posição {posicao}')

a = (1,2,6,5)
b = (3,9,5)
c = a + b
print(c)
print(c.count(5))
print(c.index(5))
print(c.index(5,4))




