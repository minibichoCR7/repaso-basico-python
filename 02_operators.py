#operadores aritmeticos y de concatenacion

print(3 + 4) #suma
print(3 - 4) #resta
print(3 * 4) #multiplicacion
print(3 / 4) #division
print(10 % 3) #modulo (resto de la division)
print(10 // 3) #division entera (parte entera de la division)
print(2 ** 3) #potencia (2 elevado a 3)


print("hola " + "phyton " + "¿Qué tal?") #concatenacion de strings
#print("hola" - "phyton") estp da error
#print("hola " + 3)  esto da error no se pueden concatenar string con int si se podria con str(3)
print("hola " + str(3))  #esto si funciona

print(1 + 2 -3 * 4 / 5 ** 6) #operaciones combinadas se pueden combinar todas las operaciones
#se siguen las reglas matematicas de prioridad de operaciones (potencias, multiplicaciones y divisiones, sumas y restas)

print("hola " * 5)  #repeticion de strings
print("hola" *(3*3)) #repeticion de strings con operacion matematica


my_float=2.5*2
print("hola " * int(my_float))  #repeticion de strings con variable float convertida a int


#operadores comparativos

print(3 > 4)  #mayor que
print(3 < 4)  #menor que
print(3 >= 4)  #mayor o igual que
print(3 <= 4)  #menor o igual que
print(3 == 4) #igual que
print(3 != 4) #distinto que
print(3>4 == 4) #se pueden combinar operadores comparativos


print("hola" > "phyton") #comparacion de strings (ordena alfabeticamente) por ASCII
print("hola" < "phyton") 
print("hola" >= "phyton")
print("hola" <= "phyton")
print("hola" == "hola")   
print("hola" != "phyton")

#en el caso que quieras que la comparacion de strings no sea alfabetica si no por longitud usa len()
print(len("hola") > len("phyton"))


#operadores logicos

print(3 > 4 and "hola" > "phyton")
print(3 > 4 or "hola" > "phyton")
print(3 < 4 and "hola" < "phyton")
print(3 < 4 or "hola" < "phyton")
print(3 < 4 and ("hola" < "phyton" and 4 == 4))
print(not(3 > 4))