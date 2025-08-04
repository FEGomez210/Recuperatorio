"""Ejercicio 1: Dado una lista simple de python (array) de 15 superheroes realizar dos funciones recursivas:
a) funcion recursiva  para buscar, determinar si Capitan America esta en la lista.
b) funcion recursiva para listar los superheroes de la lista."""

superheroes=[
    "Spider-Man",
    "Iron Man",
    "Capitan America",
    "Thor",
    "Hulk",
    "Black Widow",
    "Doctor Strange",
    "Black Panther",
    "Scarlet Witch",
    "Wolverine",
    "Storm",
    "Ant-Man",
    "Captain Marvel",
    "Daredevil",
    "Falcon",
]

def buscar(lista, name, index=0):
    if index >= len(lista):
        return False
    if lista[index] == name:
        return True
    return buscar(lista, name, index + 1)

def list(lista, index=0):
    if index >= len(lista):
        return
    print(lista[index])
    return list(lista, index + 1)

print("a) ")
if buscar(superheroes, "Capitan America"):
    print("Capitan America está en la lista.")
else:
    print("Capitan America no está en la lista.")

print("b) Lista de superheroes: ")
list(superheroes)