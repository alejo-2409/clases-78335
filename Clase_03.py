#  Actividad: Colecciones 1
# Consigna:

# Utilizando todo lo que sabes sobre cadenas, listas y sus métodos internos, transforma este texto:

# texto = "gordon lanzó su curva&strawberry ha fallado por un pie! -gritó Joe Castiglione&dos pies -le corrigió Troop&strawberry menea la cabeza como disgustado… -agrega el comentarista"
# # 1. Separar en partes
# partes = texto.split("&")

# 2. Dar formato
# resultado = []
# resultado.append(partes[0].capitalize() + "...")  # Primera línea
# resultado.append("- " + partes[1][0].upper() + partes[1][1:] + ".")  # Segunda línea
# resultado.append("- " + partes[2][0].upper() + partes[2][1:].replace(" -", " ") + ".")  # Tercera línea
# resultado.append("- " + partes[3][0].upper() + partes[3][1:] + ".")  # Cuarta línea
# # 3. Mostrar resultado final limpio
# print("\n".join(resultado))
# Transforma el texto en:
'''
- Gordon lanzó su curva...

- Strawberry ha fallado por un pie! -gritó Joe Castiglione.

- Dos pies le corrigió Troop.

- Strawberry menea la cabeza como disgustado… -agrega el comentarista.
'''
# Lo único prohibido es modificar directamente el texto

# Duración: 20 minutos



"""Actividad: Colecciones 2
Consigna: Analizar e interpretar los siguientes conjuntos en Python.

Ejemplo 1:
"""
# my_set_1 = set([1, 2, 3])

# my_set_2 = set([3, 4, 5])

# my_new_set = my_set_1.union(my_set_2)

# print("Ejemplo 1: ", my_new_set)

# #Ejemplo 2:

# my_set_1 = set([1, 2, 3])

# my_set_2 = set([3, 4, 5])

# my_new_set = my_set_1.intersection(my_set_2)

# print("Ejemplo 2: ", my_new_set)

# Ejemplo 3:

# my_set_1 = set([1, 2, 3])

# my_set_2 = set([3, 4, 5])

# my_new_set = my_set_1.difference_update(my_set_2)
# my_new_set = my_set_1.difference_update(my_set_2)

#print("Ejemplo 3: ",my_new_set)

# prueba = {1,2,3,4,5}
# prueba.remove(3)
# prueba.discard(4)
# prueba.discard(5)
# prueba.remove(6)

# v2
# prueba = {1,2,3,4,5}
# prueba.difference_update([3,4,5,6])

# print ('prueba', prueba)

"""¡Importante!

¡Ejecuta el código para analizar cada una de las salidas!





Actividad: Colecciones 3
Consigna:

Escribir un programa que guarde en una variable en un diccionario {'Dolar':'$','Euro':'€', 'Libra':'£'}.

Luego se le deberá solicitar al usuario que ingrese la divisa que desea visualizar.

En el caso de ingresar una divisa no existente en nuestro diccionario, deberemos indicarle con un mensaje de notificación que la divisa no se encuentra disponible.

Duración: 15 a 20 minutos

Actividad: Operadores relacionales
Consigna: Calcular el resultado de cada expresión. En una lista encontraremos diferentes operaciones relacionales, calcular mentalmente el resultado de cada expresión y almacenarlo en una nueva lista que contendrá únicamente valores lógicos True y False.

Sugerencia. Si necesitas ayuda, deja que Python calcule estas expresiones por ti """

# expresiones = [

# False == True,

# 10 >= 2*4,

# 33/3 == 11,

# True > False,

# True*5 == 2.5*2

# ]
# print(expresiones[0])
# print(expresiones[1])
# print(expresiones[2])
# print(expresiones[3])
# print(expresiones[4])

"""Duración: 10 minutos

Actividad: Operadores lógicos
Consigna: Calcular el resultado de cada expresión y almacenarlo en una nueva lista.

En una lista encontraremos diferentes operaciones lógicas. Calcular mentalmente el resultado de cada expresión y almacenarlo en una nueva lista la cual contendrá únicamente valores lógicos True y False.

Sugerencia: si necesitas ayuda, deja que Python calcule estas expresiones por ti! """

expresiones = [

not False,

not 3 == 5,

33/3 == 11 and 5 > 2,

True or False,

True*5 == 2.5*2 or 123 >= 23,

12 > 7 and True < False]
print(expresiones[0])
print(expresiones[1])
print(expresiones[2])
print(expresiones[3])
print(expresiones[4])
print(expresiones[5])

"""Duración: 10 minutos

Actividad: Expresiones anidadas
Consigna: Crear una variable que almacene si se cumplen todas las condiciones.

A partir de dos variables llamadas NOMBRE y EDAD, debes crear una variable que almacene si se cumplen todas las siguientes condiciones, encadenando operadores lógicos en una sola línea:

NOMBRE sea diferente de cuatro asteriscos “”

EDAD sea mayor que 5 y a su vez menor que 20

Que la longitud de NOMBRE sea mayor o igual a 4 pero a la vez menor que 8

EDAD multiplicada por 3 sea mayor que 35

Desde un input conseguir las variables:

nombre = INPUT!!!

edad = INPUT!!!!

Duración: 10 minutos


"""