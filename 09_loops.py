### Loops ###

# While

my_condition = 0

while my_condition < 10:
    print(my_condition)
    my_condition += 2  # esto es igual a my_condition = my_condition + 1
else: # es opcional
    print("Mi condicion es mayor o igual que 10")


print("la ejecucion continua")


while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
        print("Mi condicion es 15")
        break # rompe el bucle
    print(my_condition)


print("la ejecucion continua")

#for

my_list = [35, 24, 62, 52, 30, 30, 17]

for element in my_list:
    print(element)


my_tuple = (35, 1.77, "Hector","Carretero", "Hector")

for element in my_tuple:
    print(element)


my_set = {"Hector", "Carretero", 20}

for element in my_set:
    print(element)


my_dict = {
    "Nombre":"Hector",
    "Apellido":"Carretero", 
    "Edad":20, 
    1:"Python"
    }

for element in my_dict:
    print(element)
    if element == "Edad":
        break # rompe el bucle
    print("se ejecuta")
    
else:
    print("El bucle for para mi dicconario ha terminado")

print("la ejecucion continua")


for element in my_dict:
    print(element)
    if element == "Edad":
        continue # rompe el bucle
    print("se ejecuta")
    
else:
    print("El bucle for para mi dicconario ha terminado")



















