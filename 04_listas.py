#Listas

my_list = list()
my_other_list = []

print(len(my_list))

my_list = [35, 24, 62, 52, 30, 30, 17]

print(my_list)
print(len(my_list))

my_other_list = [35, 1.77, "Hector", "Carretero"] #el primer elemento es el 0

print(my_other_list)
print(type(my_other_list))

print(my_other_list[0])
print(my_other_list[1])
print(my_other_list[-1])
print(my_other_list[-3])
print(my_other_list[-4])
#print(my_other_list[-5]) esta da error por que no existe el indice -5
#print(my_other_list[4]) esta da error por que no existe el indice 4
#print(my_other_list.count()) esta da error por que count necesita un parametro
print(my_other_list.count("Carretero")) #cuenta cuantas veces aparece el elemento en la lista

age, height, name, surname = my_other_list # para desempaquetar la lista en variables se necesitan tantas variables como elementos en la lista
print(name)

name, height, age, surname = my_other_list[2],my_other_list[1],my_other_list[0],my_other_list[3]
print(name)
print(age)

print(my_list + my_other_list) #se pueden concatenar listas

print([1,2,3,4])

#print(my_list - my_other_list)
#print(my_list * my_other_list)

my_other_list.append("google") #añade un elemento al final de la lista
print(my_other_list)

my_other_list.insert(1, "Azul") #inserta un elemento en la posicion que le digas y desplaza los demas
print(my_other_list)

my_other_list.remove("Azul") #elimina el primer elemento que encuentre con ese valor
print(my_other_list)   

print(my_list)
my_list.remove(30) # elimina el primer valor que encuentre no todos
print(my_list)

print(my_list.pop()) #elimina el ultimo elemento de la lista
print(my_list)

my_pop_element =my_list.pop(2) #elimina el elemento en la posicion que le digas y te devuelve el valor
print(my_pop_element) 
print(my_list)

del my_list[2] #elimina el elemento en la posicion que le digas pero no te devuelve el valor   
print(my_list)

my_new_list = my_list.copy() #copia la lista en otra variable

my_list.clear() #elimina todos los elementos de la lista
print(my_list)
print(my_new_list)

my_new_list.reverse() #invierte el orden de la lista
print(my_new_list)

my_new_list.sort() #ordena la lista de menor a mayor
print(my_new_list)

print(my_new_list[1:2]) #slice de listas funciona igual que en strings, un slice es una sublista que es una parte de la lista original