# uso de listas en python

campers = ["Andres", "julian", "Alberth"]
print(campers)

# len()
print(len(campers))

# append() : Agrega al final
campers.append("Nicolle")
print(campers, len(campers))

# pop([indice]) : Elimina y devuelve el elemento indicado (por defecto es el último)
elem = campers.pop()
print(elem, campers, len(campers))

grupo = ["Sebastian", "Samuel", "Jaime"]
#campers.append(grupo)  asi no porque agrega una lista
# Extend: Añade todos los elementos de otra lista
campers.extend(grupo)
print(campers, len(campers))

# Index(): devuelve la posición de la primera ocurrencia
try: 

    pos = campers.index("Sebastian")
    print(pos)
    pos = campers.index("Luz")
    print(pos)
except ValueError:
    print("No se encuentra en la lista.")

# In / Not in: 
# Verifica (True or False) si un elemento esta en la lista

print("Sebastian" in campers)
print("Luz" not in campers)

# Remove(valor):
# Elimina la primera ocurrencia del valor en la lista
campers.append("Luz")
campers.append("Daniel") 
print(campers)
campers.remove("Luz")
print(campers)

# sort
# Ordena lexicográficamente

campers.sort()
print(campers)  
campers.sort(reverse = True)
print(campers)

# slicing[ini,fin]
print(campers[1::2])

#insert(pos, elem) : inserta un elemeto en una posicion
campers.insert(0, "Junior")
print(campers)

#count(): cuneta cuantas veces aparece un valor
print(campers.count("Junior"))

#clear(): elimina todos los elemetos
# campers.clear() campers = [] o campers = list()

#sorted(): ordena sin modificar la lista
campers_ord = sorted(campers)
print(campers)
print(campers_ord)

# min(): encuentra el menor valor de la lista
menor = min(campers)
print(menor)

# Max(): encuentra el mayor valor de la lista
mayor = max(campers)

# sum(): suma los elementos númericos de la lista
# + : concatena 2 listas
print([19, 28, 20, 22] + [17, 18, 20] + [16, 17, 19])

# * : repite la lista
primos = [False] * 10
print(primos)

# Recorrido de listas

# 1. Por indice
for c in range(len(campers)):
    print(campers[c], end = ", ")

# 2. Por contenido:
for camper in campers:
    print(camper, end =", ")
