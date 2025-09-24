### Dictionaries ###

my_dict = dict() 
my_other_dict = {}

print(type(my_dict))
print(type(my_other_dict))

my_other_dict = {
    "Nombre":"Hector",
    "Apellido":"Carretero", 
    "Edad":20, 
    1:"Python"
    }


my_dict = {
    "Nombre":"Hector",
    "Apellido":"Carretero", 
    "Edad":20, 
    "Lenguajes" : {"Python", "Swift", "Kotlin"}, 
    1:1.80
    } # los diccionarios son key:value

print(my_other_dict)
print(my_dict)

print(len(my_other_dict))
print(len(my_dict))

print(my_dict["Nombre"])

my_dict["Nombre"] = "Pedro" # para cambiar el valor de una key
print(my_dict["Nombre"])

print(my_dict[1])

my_dict["Calle"] = "Calle falsa 123" # para añadir un nuevo par key:value
print(my_dict)

del my_dict["Calle"] # para eliminar un par key:value
print(my_dict)

print("Carretero" in my_dict) # busca en las keys no en los values
print("Apellido" in my_dict)

print(my_dict.items())
print(my_dict.keys())
print(my_dict.values())

my_list = ["Nombre", 1, "Piso"]


print(my_dict.fromkeys(("Nombre", 1)))

my_new_dict = dict.fromkeys(("Nombre", 1)) # crea un nuevo diccionario con las keys que le digas y los values a None
print(my_new_dict)
my_new_dict = dict.fromkeys((("Nombre", 1, "Piso")))
print(my_new_dict)
my_new_dict = dict.fromkeys(my_dict, ("tpig", "Carretero")) # ha creado un dicionario con los keys de my_dict y
#ha guardado en tudas los valores que les he pasado
my_new_dict = dict.fromkeys(my_dict, ["tpig", "Carretero"]) #igual que antes pero con una lista
print(my_new_dict)

my_values = my_new_dict.values()
print(type(my_values))

print(my_new_dict.values())
print(list(my_new_dict.values()))
print(tuple(my_new_dict))
print(set(my_new_dict))