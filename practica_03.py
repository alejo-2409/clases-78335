""" Consigna

A partir de una lista realizar las siguientes tareas sin modificar la lista original:

Borrar los elementos duplicados

Ordenar la lista de mayor a menor

Eliminar todos los números impares ( for ---- if (%2==1) ---- pop, remove )

Realizar una suma de todos los números que quedan (sum(lista))

Añadir como primer elemento de la lista la suma realizada insert(0, suma)

Devolver la lista modificada

Finalmente, después de ejecutar la función, comprueba que la suma de todos los números a partir del segundo, concuerda con el primer número de la lista"""

lista = [29, -5, -12, 17, 5, 24, 5, 12, 23, 16, 12, 5, -12, 17]

sin_duplicados = list(dict.fromkeys(lista))

print(sin_duplicados)

sin_duplicados.sort(reverse=True)
print (sin_duplicados)

for n in lista[:]:   # recorremos una copia
    if n % 2 == 1 or n % 2 == -1:   # impar (positivo o negativo)
        lista.remove(n)

print(lista)
suma = sum(lista)
print(suma)

lista.insert(0,suma)
print(lista)

valor_excluir = 40
lista_nueva = lista.copy()
lista_nueva.remove(valor_excluir)
suma_nueva = sum(lista_nueva)
print(suma_nueva)

