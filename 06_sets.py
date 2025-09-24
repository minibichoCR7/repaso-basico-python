### Sets ###


my_set = set()
my_other_set = {} # esto crea un diccionario no un set pero por que esta vacio



print(type(my_set))
print(type(my_other_set))  # inicialmente es un diccionario

my_other_set = {"Hector", "Carretero", 20}
print(type(my_other_set))

print(len(my_other_set))

#print(my_other_set[0])  # da error por que los sets no son indexados

my_other_set.add("tpig")

print(my_other_set) #un set no es una estructura ordenada

my_other_set.add("tpig") # un set no admite repetidos

print(my_other_set)

print("Carretero" in my_other_set) # para saber si un elemento esta en el set si esta devuelve True si no esta devuelve False
print("Carreteroo" in my_other_set)

my_other_set.remove("tpig") # elimina el elemento del set si no esta da error
print(my_other_set)

my_other_set.clear() # elimina todos los elementos del set
print(my_other_set)
print(type(my_other_set))
print(len(my_other_set))

del my_other_set # elimina la variable
#print(my_other_set)  NameError: name 'my_other_set' is not defined

my_set = {"Hector", "Carretero", 20}
my_list = list(my_set) # convierte el set en una lista no muy recomendable por que no sabes orden
print(my_list)
print(type(my_list))
print(my_list[0])

my_other_set = {"Kotlin", "Swift", "Python"}

my_new_set = my_set.union(my_other_set) # une dos sets
print(my_new_set)
print(my_new_set.union(my_new_set).union({"Java", "C"})) # los repetidos los ignora pero los nuevo si los imprime

print(my_new_set.difference(my_set)) # muestra los elementos que estan en my_new_set pero no en my_set
