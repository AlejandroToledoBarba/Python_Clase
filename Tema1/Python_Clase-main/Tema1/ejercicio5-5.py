user = "root"
password = "toor"
intento = 0


while intento < 3:
    user_input = input("Introduce tu nombre de usuario: ")
    password_input = input("Introduce tu contraseña: ")
    intento +=1
    if user_input == user:
        print("Bienvenido maniga!")
        break
    else:
        print(f"Fallaste crack, te quedan {3 - intento} ")
else:
    print("Numero de intentos agotados, te vas baneado")
    
