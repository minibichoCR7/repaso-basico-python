### exception handling ###

number_one, number_two = 5,1
number_two = "1"

#el try y el except son obligatorios el else y el finally son opcionales

try: # sirve para probar un bloque de codigo y si este da algun tipo de error va al except
    print(number_one + number_two)
    print("No se ha producido un error")
except: # al dar un error imprime el except
    print("Se ha producido un error")
else:
    print("La ejecucion continua")
finally: # se ejecuta siempre pase lo que pase
    print("si la ejecucion continuara")

# try except else finally

try: # este al no da error imporime todo sin problemas
    print(5 * 2)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")
else:# se ejecuta si no hay ningun problema
    print("La ejecucion continua")
finally: # se ejecuta siempre pase lo que pase
    print("si la ejecucion continuara")


# Exceptions por tipo 

try: # este al no da error imporime todo sin problemas
    print(number_one + number_two)
    print("No se ha producido un error")
except ValueError:
    print(f"Se ha producido un error de tipo {ValueError}")
except TypeError:
    print(f"Se ha producido un error de tipo {TypeError}")



# Captura de la informacion de la excepción

try: # este al no da error imporime todo sin problemas
    print(number_one + number_two)
    print("No se ha producido un error")
except Exception as error: #el as sirve para guardar el error
    print(f"Hay un error de tipo {type(error)}")
