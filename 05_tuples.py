# tuplas

my_tuple = tuple()
my_other_tuple = (35, 60, 30)

my_tuple = (35, 1.77, "Hector","Carretero", "Hector")
my_other_tuple

print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_tuple[-1])
#print(my_tuple[4]) IndexError
#print(my_tuple[-6]) IndexError

print(my_tuple.count("Hector")) # cuenta cuantas veces aparece el elemento en la tupla
print(my_tuple.count("Tony")) # cuenta cuantas veces aparece el elemento en la tupla
print(my_tuple.index("Carretero")) # te dice en que posicion esta el elemento
print(my_tuple.index("Hector")) # te dice en que posicion esta el primer elemento que encuentra

#my_tuple[1] = 1.88  da error por que las tuplas son inmutables

print(my_tuple + my_other_tuple) # se pueden concatenar tuplas

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

print(my_sum_tuple[3:6]) # slicing en tuplas 

my_tuple = list(my_tuple) # convierte la tupla en una lista
print(type(my_tuple))
print(my_tuple)
my_tuple[4] = "Manolo"
my_tuple.insert(1, "Azul")
print(my_tuple)
my_tuple = tuple(my_tuple) # convierte la lista en una tupla
print(type(my_tuple))
print(my_tuple)