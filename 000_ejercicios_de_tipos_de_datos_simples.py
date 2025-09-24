#https://aprendeconalf.es/docencia/python/ejercicios/

"""
Ejercicio 1
Escribir un programa que muestre por pantalla la cadena ¡Hola Mundo!.
"""
print("¡Hola Mundo!.")


"""
Ejercicio 2
Escribir un programa que almacene la cadena ¡Hola Mundo! en una variable y luego muestre por pantalla el contenido de la variable.
"""
hola_mundo = "¡Hola Mundo!"
print(hola_mundo)



"""
Escribir un programa que pregunte el nombre del usuario en la consola y después de que el usuario lo introduzca muestre por 
pantalla la cadena ¡Hola <nombre>!, donde <nombre> es el nombre que el usuario haya introducido.
"""
nombre = input("Cual es tu nombre: ")
apellido = input("Cual es tu apellido: ")
print(f"Hola {nombre} {apellido}, encantado")


"""
Ejercicio 4
Escribir un programa que muestre por pantalla el resultado de la siguiente operación aritmética 
.
"""
print(((3 + 2) / (2 * 5)) ** 2)



"""
Escribir un programa que pregunte al usuario por el número de horas trabajadas y el coste por hora. 
Después debe mostrar por pantalla la paga que le corresponde.
"""
horas_trabajadas=input("Cuantas horas trabajas: ")
sueldo_por_hora=input("cuanto cobras la hora: ")
print("El sueldo que te corresponde es:", int(horas_trabajadas) * int(sueldo_por_hora))




"""
Ejercicio 6
Escribir un programa que lea un entero positivo, 
, introducido por el usuario y después muestre en pantalla la suma de todos los enteros desde 1 hasta 
. La suma de los 
 primeros enteros positivos puede ser calculada de la siguiente forma:

"""
n = int(input("Introduce un numero entero positivo: "))
suma = (n*(n+1))//2
print("La suma de los", n, "primeros enteros positivos es:", suma)



"""
Ejercicio 7
Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), calcule el índice de masa corporal y lo almacene en una variable,
 y muestre por pantalla la frase Tu índice de masa corporal es <imc> donde <imc> es el índice de masa corporal calculado redondeado con dos decimales.
"""
peso = float(input("Cuanto pesas en kg: "))
estatura = float(input("cuanto mides en m: "))
imc= peso /estatura**2
print("tu imc es: %.2f" %imc)



"""
Ejercicio 8
Escribir un programa que pida al usuario dos números enteros y muestre por pantalla la <n> entre <m> da un cociente
 <c> y un resto <r> donde <n> y <m> son los números introducidos por el usuario,
 y <c> y <r> son el cociente y el resto de la división entera respectivamente.
"""
n= int(input("Introduce un numero entero n: "))
m= int(input("Introduce un numero entero m"))
c= n//m
r= n%m
print(f"{n} entre {m} da un cociente {c} y un resto {r}")



"""

"""


"""

"""


"""

"""


"""

"""