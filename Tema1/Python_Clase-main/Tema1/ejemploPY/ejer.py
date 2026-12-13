import random

num_adivinar = random.randint(1, 1000)

valor = int(input("Adivina un número entre 1 y 1000: "))

if valor == num_adivinar:
    print("¡Correcto! Has adivinado el número.")
else:
    intentos = 0
    while valor != num_adivinar:
        intentos += 1
        if valor < num_adivinar:
            print("El número es mayor. Intenta de nuevo.")
        else:
            print("El número es menor. Intenta de nuevo.")
        valor = int(input("Adivina un número entre 1 y 1000: "))
    print(f"Enhorabuena, el número correcto era {num_adivinar}. Lo lograste en {intentos + 1} intentos.")