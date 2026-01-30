


# ejercico 10
t = ('C', 'h', 'R', 'm', 'A', 's', 'M', 'o', 'T', 'y', 'c')

mayusculas = tuple(c for c in t if c.isupper())
minusculas = tuple(c for c in t if c.islower())

t_modificada = mayusculas + minusculas
print(t_modificada)

# ejercicio 11
x = (3, 4, 2, 5, 5, 5, 2, 3)

x_ordenada = tuple(sorted(x))

print(x_ordenada)

# ejercicio 12
animales = "gato, perro, canario, pescado, conejo, hámster"

lista_animales = [animal.strip() for animal in animales.split(",")]

tupla_animales = tuple((animal.capitalize(), len(animal)) for animal in lista_animales)

print(tupla_animales)
