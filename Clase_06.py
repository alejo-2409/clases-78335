# #MAP
# lista = [1,2,3,4,5,6,7,8,9]
# def elevar_al_cuadrado(valor):
#     return valor**2

# # datos_mapeados = map(elevar_al_cuadrado, lista)
# datos_mapeados = map(lambda valor: valor**2, lista)

# print(list(datos_mapeados))


"""

Actividad: Conversiones tipos de datos
Consigna: Pasaremos de milímetros a metros según el parámetro de la función.

Realiza una función que, dependiendo de los parámetros que reciba, convierta a milímetros o a metros.

1- Si recibe un argumento, supone que son milímetros y convierte a metros, centímetros y milímetros.

2- Si recibe 3 argumentos, supone que son metros, centímetros y milímetros y los convierte a milímetros.

Duración: 15 minutos"""

# resolucion profesor

def conversor (valor1, valor2=None, valor3=None):
    try:
        if valor2 is None and valor3 is None:
            metros_finales = valor1//1000
            milimetros_restantes = valor1%1000 
            centimetros_finales = milimetros_restantes//10
            milimetros_finales = milimetros_restantes%10 
            return (
                f'Los {valor1} milímetros se convierten en {metros_finales}mts,'''
                f' {centimetros_finales}cm, {milimetros_finales}mm'
            )

        elif valor2 is not None and valor3 is not None:
            milimetros_totales = valor1 * 1000 + valor2*10 + valor3
            return(
                f'Con {valor1} mts,'
                f' {valor2}cm, {valor3}mm el total de milímetros calculados es {milimetros_totales} mm'
            )
        else:
            4/0

    except ZeroDivisionError:
        return 'No pasaste la cantidad correcta de valores'
    except Exception as error:
        # return f'Tuviste un problema! {error}'
        # return f'Tuviste un problema! {type{error}}'
        # return f'Tuviste un problema del tipo {type(error).__name__}'
        return f'Tuviste un problema del tipo {type(error).__name__} {error}'
    


print(conversor(15))
print(conversor(5,23,25))
print(conversor('523'))
print(conversor(0,22))



"""Repaso: Argumentos y parámetros
Consigna: ¿Es posible que de alguna forma le digamos a Python cuándo queremos pasar un argumento por referencia o por valor?

Contesta mediante el chat de Zoom

Duración: 5 minutos

Actividad: Conversiones tipos de datos
Consigna: Pasaremos de milímetros a metros según el parámetro de la función.

Realiza una función que, dependiendo de los parámetros que reciba, convierta a milímetros o a metros.

1- Si recibe un argumento, supone que son milímetros y convierte a metros, centímetros y milímetros.

2- Si recibe 3 argumentos, supone que son metros, centímetros y milímetros y los convierte a milímetros.

Duración: 15 minutos"""



"""Actividad: Desafío de errores
Consigna:

En la función de nuestro ejercicio hay un fallo potencial, averigua cuándo sucede y retorna el valor None en ese caso especial, en cualquier otro caso devuelve el resultado normal de la función.

>>> def dividir(a, b):

return a/b

Pista: Valor indeterminado

Duración: 15 minutos

Actividad: Desafío de excepciones
Consigna:

Tomando la solución del ejercicio anterior, en lugar de devolver None al dividir entre cero, tienes que capturar una excepción que muestre por pantalla EXACTAMENTE el mensaje: “No se puede dividir entre cero”; si falla el código

>> def dividir(a, b):

if b == 0:

return None

return a/b

Duración: 15 minutos

Para pensar
Con lo aprendido hasta el momento en la clase están listos para responder ¿qué son los diagramas de clases?

Ejemplo en vivo
Vamos a ingresar a DrawIO y aprenderemos cómo usarlo.

Actividad: Nuestro primer DC
Consigna:

Representa mediante un diagrama de clases el siguiente escenario:

Una aplicación necesita almacenar información sobre empresas, sus empleados y sus clientes. Ambos se caracterizan por su nombre y edad y derivan de una clase llamada Persona.

Los empleados tienen un sueldo bruto, los empleados que son directivos tienen una categoría, así como un conjunto de empleados subordinados.

De los clientes además se necesita conocer su teléfono de contacto.

La aplicación necesita mostrar los datos de empleados y clientes.

Duración: 30 minutos

Ejemplo en vivo
¡Por último! Veamos un pequeño ejemplo de POO en Python.

Importante: El ejemplo que mostraremos a continuación es únicamente introductorio, en próximas sesiones se profundizará en la temática expuesta.

Notebook: Clases_en_Python.ipynb

Cierre y preguntas
Resumen de la clase repasando los puntos clave vistos durante la unidad. Espacio para consultas finales.

Duración: 10 minutos


"""