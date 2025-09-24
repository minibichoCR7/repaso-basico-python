#Strings

my_string = "mi string"
my_other_string = "mi otro string"

print(len(my_string))
print(len(my_other_string))
print(my_string + " " + my_other_string)

my_new_line_string = "este es un string\ncon salto de linea"
print(my_new_line_string)

my_tab_string = "este es un string\tcon tabulacion"
print(my_tab_string)

my_scape_string = "\teste es un string\nescapado"
print(my_scape_string)

my_scape_string = "\\t este es un string\\n escapado"
print(my_scape_string)



#formateo
name, surname, age = "Héctor","Carretero",20

print("mi nombre es {} {} y mi edad es {}".format(name,surname,age))
print("mi nombre es %s %s y mi edad es %d" %(name,surname,age)) #algo mejor por que es mas especifico e imprime el tipo de dato correcto
print(f"mi nombre es {name} {surname} y mi edad es {age}")#si quieres poner los datos tal cual este es el mejor mas rapido
#esto es mas limpio que el de abajo
print("mi nombre es " + name + " " + surname + " y mi edad es " + str(age))

#desempaquetado de caracteres
language = "python"
#a, b = language error por que hay mas caracteres que variables
a, b, c, d, e, f = language
print(a)
print(b)
print(c)


#division

language_slice = language[1:3] #empieza en el indice 1 y va hasta el 3 pero sin incluirlo
print(language_slice)


language_slice = language[1:]
print(language_slice)

language_slice = language[:6]
print(language_slice)

language_slice = language[-2]
print(language_slice)


language_slice = language[0:6:2] #de 2 en 2
print(language_slice)

#reverse

reversed_language = language[::-1]
print(reversed_language)

# funciones

print(language.capitalize()) #pone la primera letra en mayuscula
print(language.upper()) #pone todo en mayuscula
print(language.count("t")) #cuenta las letras t que hay en la variable language
print("1".isnumeric()) #comprueba si es un numero
print(language.isnumeric()) 
print(language.lower()) #pone todo en minuscula
print(language.upper().isupper()) #pone todo en mayuscula y comprueba si es mayuscula
print(language.lower().isupper()) 