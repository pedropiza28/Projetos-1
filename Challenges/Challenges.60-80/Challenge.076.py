produtos = (
    ('pizza', 45.90),
    ('Hamburguer', 28.50),
    ('sushi',62),
    ('Tapioca', 15)
)
#fez uma tupla de tuplas
for nome, valor in produtos:
    print(f'{nome}: {valor}')
#identifica que cada termo da tupla maior tem 2 termos dentro, então ao invés de:
#"for c in produtos"
    #em que c seria cada termo da tupla produtos, então c1 = 'pizza', 45.90
#o for agora tem 2 valores separados, um pra cada valor dos termos da tupla maior