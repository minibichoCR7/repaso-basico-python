### clases ###

class MyEmptyPerson:  #las clases pyeeden llevar mayusculas
    pass # sirve para evitar errores sin pasar datos
    

print (MyEmptyPerson)


class Person:
    def __init__(self, name, surname, alias = "sin alias"): # el uso del self es obligatorio y se refiere a si mismo a la clase
        #self.name = name
        #self.surname = surname
        self.full_name = f"{name} {surname} {(alias)}"
    def walk(self):
        print(f"{self.full_name} está caminando")

my_person = Person("Hector", "Carretero")
print(my_person.full_name)
my_person.walk()

my_other_person = Person("hector", "carretero", "tpig")
print(my_other_person.full_name)
my_other_person.walk()
my_other_person.full_name= 666
print(my_other_person.full_name)