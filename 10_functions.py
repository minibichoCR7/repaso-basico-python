### functions ###

def my_function(): #definicion de la funcion
    print("Esto es una funcion")

my_function() #llamada a la funcion
my_function()
my_function()

def sum_two_values (first_value, second_value):
    print(first_value + second_value)

sum_two_values(5, 7)
sum_two_values(54754, 71231)
sum_two_values("5","7") # concatena los strings
sum_two_values(1.4, 5.2)

def sum_two_values_with_return (first_value, second_value):
    my_sum = first_value + second_value
    return my_sum

my_result = sum_two_values_with_return(10, 5)
print(my_result)
my_result = sum_two_values_with_return(15.7, 5)
print(my_result)

def print_name(name,surname):
    print(f"{name} {surname}")


print_name(surname = "Hector", name = "tpig")

def print_name_with_default(name, surname, alias="Sin alias"): #si no se le pasa ningun alias pondra el valor por defecto que se ha puesto al definir la funcion
    print(f"{name} {surname} {alias}")

print_name_with_default("Hector", "Carretero", "tpig") 
print_name_with_default("Hector", "Carretero") 

def print_texts(*text): # el asterisco hace que puedas pasar los valores que quieras
    print(text)

print_texts("hola", "Python", "Java")

def print_upper_texts(*texts): # usar un bucle for para recorrer los valores que te pasen es otra manera de imprimirlo
    print(type(texts))
    for text in texts:
        print(text.upper())

print_upper_texts("hola", "Python", "Java")