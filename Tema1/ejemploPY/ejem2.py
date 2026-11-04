num1 = int(input("Ingrese el primer operador: "))
num2 = int(input("Ingrese el segundo operador: "))
opr = input("Ingrese el operador (+, -, *, /): ")

resultado = eval(f"{num1} {opr} {num2}")
print(f"El resultado de {num1} {opr} {num2} es: {resultado}")