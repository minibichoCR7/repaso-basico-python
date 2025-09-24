### Modules ###

#import my_module manera de importar todo lo de my_module
#from 10_functions import sum_two_values da error por que el tipado no es correcto
from my_module import sumValue, print_value #solo importas las funciones que tu quieras

#my_module.sum(5, 3, 1) manera de llamarlo si importas todo el modulo
#my_module.print_value("hola python")

sumValue(5, 4, 2) # si lo imprimes con from no hace falta poner el modulo antes directamente con la funciona vale
print_value("Hola python!")






