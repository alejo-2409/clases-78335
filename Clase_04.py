# if input('Ingrese un valor: '):
    # print('Usted ingresó un valor!')

# ==================================================
# ==================================================
# ==================================================

#Cosas  que se pueden tener en la parte condicional
# if True:
#     ...
#     pass

# if True:
#     ...
#     pass
# else:
#     ...
#     ...
#     ...

# if True:
#     ...
#     pass
# elif True:
#     ...
#     ...
#     ...

# if True:
#     ...
#     pass
# elif True:
#     ...
#     ...
#     ...
# elif True:
#     ...
#     ...
    # ...


#  ==================================================
# ==================================================
# ==================================================

"""Escribe un programa que pida al usuario cuantos números quiere introducir. Luego lee todos los números y realiza una media aritmética."""
# cantidad_numeros = int(input("Qué cantidad de números quiere introducir?"))

#Resuelto con While

# while cantidad_numeros:  #  a no ser que sea 0 siempre va a ser True
#     print (cantidad_numeros)
#     cantidad_numeros -= 1

# Otra forma
# tope = 1 
# while cantidad_numeros >= tope:
#     print (tope)
#     tope += 1

# Otra forma 2
# tope = 1 
# while True:
#     if tope >= cantidad_numeros:
#         break
#     print (tope)
#     tope += 1

# cantidad_numeros = int(input("Qué cantidad de números quiere introducir?"))
# suma = 0
# contador = cantidad_numeros
# while contador:  #  a no ser que sea 0 siempre va a ser True
#      suma += int(input("ingrese valor a calcular: "))
#      contador -= 1
     
# print ("La media de los valores ingresador es", suma/cantidad_numeros)


# Ejemplo con FOR
# cantidad_numeros = int(input("Qué cantidad de números quiere introducir?"))

# suma = 0
# for _ in range(cantidad_numeros):
#     suma += int(input(" Ingrese valor a calcular: "))
# print('la media de los valores ingresador es', suma / cantidad_numeros)


""" Utilizando la función range() y la conversión a listas, genera las siguientes listas dinámicamente:
-Todos los números del 0 al 10 [0, 1, 2, ..., 10]
-Todos los números del -10 al 0 [-10, -9, -8, ..., 0]
-Todos los números pares del 0 al 20 [0, 2, 4, ..., 20]
-Todos los números impares entre -20 y 0 [-19, -17, -15, ..., -1]
-Todos los números múltiples de 5 del 0 al 50 [0, 5, 10, ..., 50]

🖐 Ayuda: la conversión de listas es mi_lista=list(range(inicio,fin,salto))"""

# # -Todos los números del 0 al 10 [0, 1, 2, ..., 10]
# print(list(range(11)))
# # -Todos los números del -10 al 0 [-10, -9, -8, ..., 0]
# print(list(range(-10,1)))
# # -Todos los números pares del 0 al 20 [0, 2, 4, ..., 20]
# print(list(range(0,21,2)))
# # -Todos los números impares entre -20 y 0 [-19, -17, -15, ..., -1]
# print(list(range(-19, 0, 2)))
# # -Todos los números múltiples de 5 del 0 al 50 [0, 5, 10, ..., 50]
# print(list(range(0,51,5)))

# # Guarda el índice duplicado.
# numeros = [1, 2, 3, 4, 5]
# for i in range(len(numeros)):
#     numeros[i] *= 2
# print(numeros)

#  ==================================================
# ==================================================
# ==================================================

"""Escribe un programa que lea dos números por teclado y permita elegir entre 4 opciones en un menú:
Mostrar una suma de los dos números
Mostrar una resta de los dos números (el primero menos el segundo)
Mostrar una multiplicación de los dos números
Si elige esta opción se interrumpirá la impresión del menú y el programa finalizará
En caso de no introducir una opción válida, el programa informará de que no es correcta. """

var1 = float(input("Ingrese el primer valor: "))
var2 = float(input ("Ingrese el segundo valor: "))

while True:
    opcion = input('''
        MENU
    1.Suma
    2.Resta
    3.Multiplicación
    4.Salir
    Elija una opción: 
    ''')

    if opcion == '1':
        print (f'La suma de los valores {var1} y {var2} es {var1 + var2}')
    elif opcion == '2':
        print (f'La resta de los valores {var1} y {var2} es {var1 - var2}')
    elif opcion == '3':
        print (f'La multiplicación de los valores {var1} y {var2} es {var1 * var2}')
    elif opcion == '4':
         print ("Hasta luego...")
         break
    else:
        print("Ingrese una opción válida")
