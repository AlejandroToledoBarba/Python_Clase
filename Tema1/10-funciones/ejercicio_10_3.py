# Python de Cero a Experto · 2º SMR (módulo optativo)
# 10. Funciones · Ejercicio 10.3 (solución)
# Pide un número del 1 al 20 y comprueba si está en [6, 14, 11, 3, 2, 1, 15, 19]. Usa una función para validar el rango y otra para buscar en la lista, pensadas para poder reutilizarlas.
# Este programa pide datos por teclado: ejecútalo y escribe las respuestas en la terminal.

def en_rango(n, minimo, maximo):
    return minimo <= n <= maximo    #marca, en base al valor minimo y maximo el rango de la lista, y si el numero que has escrito está dentro. return devuelve el valor de la funcion a donde se la requiera

def esta_en_lista(n, lista):
    return n in lista               #comprueba si el valor escrito está en la lista, dando true o false

NUMEROS = [6, 14, 11, 3, 2, 1, 15, 19]

n = int(input("Número del 1 al 20: "))
while not en_rango(n, 1, 20):       #siempre que lo que escribas no este en el rango te dice lo siguiente
    n = int(input("Fuera de rango. Otro número del 1 al 20: "))

if esta_en_lista(n, NUMEROS):
    print(n, "está en la lista")
else:
    print(n, "no está en la lista")
