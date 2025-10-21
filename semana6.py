# FILTER
# print(input('Ingresa el valor: '))

# lista = [1,2,3,4,5,6,7,8,9]

# def es_par(valor):
#     return valor%2==0

# datos_filtrados = filter(es_par, lista)
# # datos_filtrados = filter(lambda valor: valor%2==0, lista)

# print(list(datos_filtrados))

# MAP

# def elevar_al_cuadrado(valor):
#     return valor**2

# # datos_mapeados = map(elevar_al_cuadrado, lista)
# datos_mapeados = map(lambda valor: valor**2, lista)
# print(list(datos_mapeados))

'''

Actividad: Conversiones tipos de datos
Consigna: Pasaremos de milímetros a metros según el parámetro de la función.

Realiza una función que, dependiendo de los parámetros que reciba, 
convierta a milímetros o a metros.

1- Si recibe un argumento, supone que son milímetros y convierte a metros, 
centímetros y milímetros.

2- Si recibe 3 argumentos, supone que son metros, centímetros y milímetros y 
los convierte a milímetros.

Duración: 15 minutos

'''

# def conversor(valor1, valor2=None, valor3=None):
#     try:
#         if valor2 is None and valor3 is None:
#             metros_finales = valor1 // 1000
#             milimetros_restantes = valor1 % 1000
#             centimetros_finales = milimetros_restantes // 10
#             milimetros_finales = milimetros_restantes % 10
            
#             return (
#                 f'Los {valor1} milimetros se convierten en {metros_finales} mts'
#                 f', {centimetros_finales} cm, {milimetros_finales} mm.'
#             )
#         elif valor2 is not None and valor3 is not None:
#             milimetros_totales = valor1 * 1000 + valor2 * 10 + valor3
        
#             return (
#                 f'Con {valor1} mts'
#                 f', {valor2} cm y {valor3} mm el total de milimetros calculados es {milimetros_totales}.'
#             )
#         else:
#             4/0
    
#     except ZeroDivisionError:
#         return 'No pasaste la cantidad correcta de valores.'
#     except Exception as loquequieran:
#         # return f'Tuviste un problema! {loquequieran}'
#         # return f'Tuviste un problema! {type(loquequieran)}'
#         # return f'Tuviste un problema del tipo {type(loquequieran).__name__}!'
#         return f'Tuviste un problema del tipo {type(loquequieran).__name__}! {loquequieran}'
        
# # https://docs.python.org/es/3/library/exceptions.html#exception-hierarchy
    
# print(conversor(15))
# print(conversor(5,23,25))
# print(conversor('123'))
# print(conversor(0))
# print(conversor(0,22))




# ================================================================================
# ================================================================================

# # Trabajando con variables podriamos guardar datos sueltos como los siguientes y mostrarlos
# nombre = 'Juan'
# edad = 26

# print(nombre)
# print(edad)

# # Pero para crear mas cantidad con lo que sabemos tendrimos un monton de variables
# # nombre y edad, ademas de que no se relacionan entre si mas que por algo que
# # pongamos en el nombre de la variable

# nombre1 = 'Juan'
# edad1 = 26
# nombre2 = 'Pepe'
# edad2 = 21

# print(nombre1)
# print(edad1)
# print(nombre2)
# print(edad2)

# # entonces podriamos usar diccionarios y agruparlos un poco mas
# persona1 = {
#     'nombre': 'Juan',
#     'edad': 26
# }
# persona2 = {
#     'nombre': 'Pepe',
#     'edad': 21
# }

# print(persona1['nombre'])
# print(persona1['edad'])
# print(persona2['nombre'])
# print(persona2['edad'])

# Pero si tiene mas datos o tenemos que crear varias personas mas serian un monton
# de lineas para cada persona. Y aca entra una clase (por lo menos un ejemplo
# simple y basico de mejora en relacion a todo lo que nos brindan las 56075)

class Persona:
    """
    Esta es una clase donde se agregan todos los datos
    respecto a una persona
    """
    def __init__(self, nombre, edad):
        # Todo lo que definamos en __init__ se corre
        # al crear una instancia de la clase
        self.nombre = nombre
        self.edad = edad

#El parámetro self se refiere al objeto instanciado de esa clase sobre el cual se está invocando dicho método.
#Link de Interes: https://ejemplos.net/que-significa-self-en-python/

#Creamos un objeto persona1 que es una instancia de la clase Persona
persona1 = Persona("Juan", 26)

#Vemos el tipo de objeto que es persona1
print(type(persona1))

# Y si queremos crear a Pepe solo hariamos lo siguiente
persona2 = Persona("pepe", 21)

# Para acceder a los datos cambia de como lo haciamos con dicc
print(persona1.nombre) #Le pedimos a persona1 su nombre
print(persona1.edad) #Le pedimos a persona1 su edad
print(persona2.nombre) #Le pedimos a p2 su nombre
print(persona2.edad) #Le pedimos a p2 su edad
