import random

numero = int(input("Introduce un número: "))
print("El número generado es:", numero)
if numero > 0:
    print("El número es positivo")
elif numero < 0:
    print("El número es negativo")
else:
    print("El número es cero")
if numero % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")
if numero % 7 == 0:
    print("El número es múltiplo de 7")
else:
    print("El número no es múltiplo de 7")

es_primo = True
if numero < 2:
    es_primo = False
else:
    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primo = False
            break

if es_primo:
    print("El número es primo")
else:
    print("El número no es primo")
if numero < 0:
    print("El número no tiene raíz cuadrada real")
else:
    raiz = int(numero ** 0.5)
    if raiz ** 2 == numero:
        print("El número es un cuadrado perfecto")
    else:
        print("El número no es un cuadrado perfecto")

raiz_cubica = round(abs(numero) ** (1 / 3))
if raiz_cubica ** 3 == abs(numero):
    if numero < 0:
        print("El número es el cubo de", -raiz_cubica)
    else:
        print("El número es el cubo de", raiz_cubica)
else:
    print("El número no es el cubo de otro número entero")