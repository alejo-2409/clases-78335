"""Actividad: Función año bisiesto
Consigna

Realizar una función llamada año_bisiesto:

Recibirá un año por parámetro

Imprimirá “El año <año> es bisiesto” si el año es bisiesto

Imprimirá “El año <año> no es bisiesto” si el año no es bisiesto

Si se ingresa algo que no sea número, debe indicar que se ingrese un número.

Información a tener en cuenta:

Se recuerda que los años bisiestos son múltiplos de 4, pero los múltiplos de 100 no lo son, aunque los múltiplos de 400 sí. 
Estos son algunos ejemplos de posibles respuestas: 2012 es bisiesto, 2010 no es bisiesto, 2000 es bisiesto, 1900 no es bisiesto."""
# Mi resolucion
# def anio_bisiesto(anio):
#     if anio %4 == 0:
#         return "El año es bisiesto"
#     else:
#         return "El año no es bisiesto"
#     # else 
#     # print("Debe ingresar un año")

# anio = int(input("Ingrese un año: "))
# resultado = anio_bisiesto(anio)
# print(resultado)


# resolucion del profesor

# def anio_bisiesto(anio):

#     for caracter in anio:
#         if caracter not in '0123456789':
#             print("El valor ingresado no es numérico")
#             return

#     anio_int = int(anio)

#     if anio_int %4 == 0 and anio_int%100 != 0 or anio_int %400 ==0:
#         print(f"El año {anio} es bisiesto")
#     else:
#         print(f"El año {anio} no es bisiesto")


# anio_bisiesto(input('Ingrese un año: '))
# # dato = input('Ingrese un año: ')
# # anio_bisiesto(dato)
    # ... # se puede usar ... o pass
    # pass


"""Actividad: ¡Funciones!
Realiza una función llamada area_rectangulo() que devuelva el área del rectángulo a partir de una base y una altura. 
Calcula el área de un rectángulo de 15 de base y 10 de altura

🖐 Ayuda: El área de un rectángulo se obtiene al multiplicar la base por la altura."""

# def area_rectangulo(a,b):
#     return (a*b)

# resultado = area_rectangulo(15, 10)
# print(resultado)

#resolucion profesor

# def area_rectangulo(base=15, altura=10):
#     area = base * altura
#     return area

# print(f"El área del rectángulo es {area_rectangulo(25,30)}")
# print(f"El área del rectángulo es {area_rectangulo(altura=30)}")
# print(f"El área del rectángulo es {area_rectangulo(25)}")

"""Realiza una función llamada area_circulo() que devuelva el área de un círculo a partir de un radio. 
Calcula el área de un círculo de 5 de radio

🖐 Ayuda: El área de un círculo se obtiene al elevar el radio a dos y multiplicando el resultado por el número pi. 
Puedes utilizar el valor 3.14159 como pi o importarlo del módulo math."""
# import math
# def area_circulo(radio):
#     return radio**2 * math.pi

# circulo_area = area_circulo(5)
# print(circulo_area)


"""Realiza una función llamada relacion() que a partir de dos números cumpla lo siguiente:
Si el primer número es mayor que el segundo, debe devolver 1.

Si el primer número es menor que el segundo, debe devolver -1.

Si ambos números son iguales, debe devolver un 0.

Comprueba la relación entre los números: '5 y 10', '10 y 5' y '5 y 5'"""

# def relacion(a,b):
#     if a > b:
#         return 1
#     elif a < b:
#         return -1
#     else:
#         return 0
    
# print(relacion(1,0))
# print(relacion(5,10))
# print(relacion(10,5))
# print(relacion(10,10))

"""

Realiza una función llamada intermedio() que, a partir de dos números, devuelva su punto intermedio:

🖐 Ayuda: El número intermedio de dos números corresponde a la suma de los dos números dividida entre 2

Comprueba el punto intermedio entre -12 y 24"""

# def intermedio(a,b):
#     return (a+b)/2
   
# print (intermedio(2,3))
# print (intermedio (-12,24))


"""Realiza una función llamada recortar() que reciba tres parámetros. El primero es el número a recortar, 
el segundo es el límite inferior y el tercero el límite superior. La función tendrá que cumplir lo siguiente:
Devolver el límite inferior si el número es menor que éste

Devolver el límite superior si el número es mayor que éste.

Devolver el número sin cambios si no se supera ningún límite.

Comprueba el resultado de recortar 15 entre los límites 0 y 10"""

# def recortar(a,b,c):
#     if a < b:
#         return (f"El número es menor al límite inferior {b}")
#     elif a > c:
#         return (f"El número es mayor al límite superior {c}")
#     else:
#         return (f"El número {a} está dentro de los límites")

# print (recortar(1,2,3))
# print (recortar(15,0,10))
# print (recortar(1,0,10))



#### Ejercicios de la clase

"""Consigna:

Si las variables creadas en una función, solo existen dentro de esa función ¿Cómo explicarías esto?

variable_test = 10 def test(): print(variable_test) test()

Contesta mediante el chat de Zoom

Duración: 5 minutos"""

# def test():
#     variable_test = 'pepe' 
#     print(variable_test)
# variable_test = 10 
# test()

"""Actividad: ¿Verdadero o falso?
Consigna: ¿Qué ocurriría si lo hiciéramos al revés?

r = suma(5, 7)

¿Verdadero o falso? Contesta mediante el chat de Zoom

Duración: 5 minutos"""

# def suma(a,b):
#     return a-b
# r = suma(5, 7)
# print(r)
# r = suma(b=7, a=5)
# print(r)

"""Actividad: Welcome
Consigna: Escribir una función a la que se le pase una cadena del nombre de una ciudad y muestre por pantalla el saludo 
¡hola bienvenidx a !.

Duración: 10 minutos"""

# def bienvenido():
#     saludo = input("Inserte el nombre de su ciudad: ")
#     return f"¡Hola, bienvenidx a {saludo}!"

# print(bienvenido())

"""Actividad: Media
Consigna: Escribir una función que reciba una muestra de números en una lista y devuelva su media.

Duración: 10 minutos"""

"""Actividad: es_multiplo
Consigna: Crea un programa que le pida dos números enteros al usuario y diga por consola, si alguno de ellos es múltiplo del otro. 

La función debe llamarse es_multiplo(). Duración: 10 minutos"""

# def es_multiplo(a,b):
#     if a%b == 0:
#         return f"El número {a} es múltiplo de {b}"
#     else:
#         return f"El número {a} no es múltiplo de {b}"

# print(es_multiplo(4,2))

"""Repaso: Argumentos y parámetros
Consigna:

¿Cuál es la diferencia entre los parámetros y argumentos?

Contesta mediante el chat de Zoom

Duración: 5 minutos

Repaso: Argumentos y parámetros
Consigna: ¿Es posible que de alguna forma le digamos a Python cuándo queremos pasar un argumento por referencia o por valor?

Contesta mediante el chat de Zoom

Duración: 5 minutos

Actividad: Conversiones tipos de datos
Consigna: Pasaremos de milímetros a metros según el parámetro de la función.

Realiza una función que, dependiendo de los parámetros que reciba, convierta a milímetros o a metros.

1- Si recibe un argumento, supone que son milímetros y convierte a metros, centímetros y milímetros.

2- Si recibe 3 argumentos, supone que son metros, centímetros y milímetros y los convierte a milímetros.

Duración: 15 minutos

"""

# def conversion():
#     numero = input("Ingrese un número ")
#     datos_covertir = [int(x) for x in numero.split()]    
#     if len(datos_covertir) == 1:
#         n = datos_covertir[0]
#         return f"metros {n*1000},centímetros {n*100}, milímetros {n*10}"
#     elif len(datos_covertir) == 3:
#         return (f"milímetros1 {datos_covertir[0]/1000}, milímetros2 {datos_covertir[1]/100}, milímetrose {datos_covertir[2]/10}")
  

# print(conversion())
#####################################

# Explica filter

# lista = [1,2,3,4,5,6,7,8,9]


# def es_par(valor):
#     return valor%2==0


# datos_filtrados = filter(es_par,lista)

# print(list(datos_filtrados))

#