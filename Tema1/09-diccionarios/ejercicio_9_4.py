# Python de Cero a Experto · 2º SMR (módulo optativo)
# 9. Diccionarios · Ejercicio 9.4 (solución)
# Un profesor introduce nombre y nota de sus alumnos (hasta 10, o escribe fin). Muestra aprobados, suspensos y la nota media.
# Este programa pide datos por teclado: ejecútalo y escribe las respuestas en la terminal.

estudiantes = {}

for i in range(1, 11):
    nombre = input("Nombre del alumno (o 'fin'): ")
    if nombre == "fin":
        break
    nota = float(input("Nota: "))
    estudiantes[str(i)] = {"nombre": nombre, "nota": nota}

aprobados = []
suspensos = []
suma = 0
for datos in estudiantes.values():
    suma += datos["nota"]
    if datos["nota"] >= 5:
        aprobados.append(datos["nombre"])
    else:
        suspensos.append(datos["nombre"])

print("Aprobados:", aprobados)
print("Suspensos:", suspensos)
if len(estudiantes) > 0:        #cuenta el numero de elementos, parejas o letras que tiene algo para no dividir entre 0
    print("Nota media:", round(suma / len(estudiantes), 2))     #la suma de las notas divididas entre el numero de estudiantes y 2 para los decimales
