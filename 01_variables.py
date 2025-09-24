#variables 

"""
MyVariable = "My String variable"
print(MyVariable)

no es recomendable usar mayusculas en las variables
"""
my_string_variable = "My String variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)


my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = True
print(my_bool_variable)

#se pueden imprimir varias cosas en un print con ,
print(my_string_variable, str(my_int_variable), my_bool_variable)

print("este es el valor de la variable my_string_variable:", my_string_variable)

#variables en una sola linea aunque no es muy recomendable
name, surname, alias, edad = "Hector", "Carretero", "tpig", 20
print("Me llamo:",name, surname,  ", mi edad es:",edad, ", mi alias es:",alias)

#entrada de datos por teclado con input()
nombre=input("Como te llamas?: ")
años=input("Cuantos años tienes?: ")
print("Hola", nombre, "tienes", años, "años")

#se pueden reasignar valores a las variables    

ejemp="adios"
print(ejemp)
ejemp="hola"
print(ejemp)



#funciones del sistema

#len es la abreviacion de length (longitud) y hace justo eso decir la longitud
print(len(my_int_to_str_variable))
print(len(my_string_variable))

