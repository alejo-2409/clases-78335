#Clase 7




# class Persona:
    
#     def dame_tu_dni(self):
#         return f'dni 123 de {self}'
    
    
# persona = Persona()

# # print(persona.dame_tu_dni()) #hay que poner el paréntesis de la función porque sino solo da la definición

# # print(persona)


# # def dame_tu_dni1(param):
# #         return f'123 de {param}'

# # print(dame_tu_dni1(persona))


# # print('++++++++++++++++++++')

# # #print(persona)
# # print(persona.dame_tu_dni())




# # class Persona:
    
# #     color_de_pelo = 'rojo'
# #     color_de_ojos = 'negro'

# #     def __init__(self):
# #         self.anteojos = True
# #         self.edad = 0
# #         self._dni = '1234'
# #         print('Se creó una persona')
# #     def __str__(self):
# # 	        return f'Soy la persona con dni {self._dni}'



# #     def dame_tu_dni(self):
# #         # self.anteojos = True
# #         return f'dni {self._dni} de {self}'
    
# #     def caminar(self, param = 14):
# #         print(f'La persona caminó {param} mts')
    
    
# persona1 = Persona()
# persona2 = Persona()

# #print(persona)
# # print(persona1.dame_tu_dni())
# # print(persona2.dame_tu_dni())
# # print('++++++++++++++++++++')


# # print(persona1.color_de_pelo)
# # print(persona2.color_de_pelo)
# # print(persona1.color_de_ojos)
# # print(persona2.color_de_ojos)

# # print(f'La Persona tiene anteojos?', persona1.anteojos)

# print(persona1.dame_tu_dni())
# print(persona1._dni)

class Animal:

    onomatomeya = 'XX'

    def hablar(self):
        return f'{self.onomatomeya} {self.onomatomeya}!'
    def caminar(self, mts):
        print (f'El {type(self).__name__} camino {mts} mts')

class Perro(Animal):
    onomatomeya = 'guau'
    
class Gato(Animal):
     onomatomeya = 'miau'

    
class Pato (Animal):
     onomatomeya = 'cuac'

    
perro = Perro()
gato = Gato()
pato = Pato()

perro.caminar(5)
gato.caminar(15)
pato.caminar(25)

print(perro.hablar())
print(gato.hablar())
print(pato.hablar())