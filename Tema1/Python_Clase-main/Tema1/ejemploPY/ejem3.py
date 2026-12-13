import random
numero = random.randint(1, 100)
oportunidad = 0

while oportunidad < 5:
    intento = int(input("Adivina un número entre 1 y 100: "))
    oportunidad += 1
    if intento == numero:
        print("Que máquina has acertado!")
        break
    elif intento < numero:
        oportunidades_restantes = 5 - oportunidad
        print(f"El número es mayor. Te quedan {oportunidades_restantes} oportunidades. Intenta de nuevo.")
    else:
        oportunidades_restantes = 5 - oportunidad
        print(f"El número es menor. Te quedan {oportunidades_restantes} oportunidades. Intenta de nuevo.")


if oportunidad == 5 and intento != numero:
    print(f"Tontopolla el número de los cojones era {numero}.")