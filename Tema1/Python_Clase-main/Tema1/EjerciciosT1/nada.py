estudiante = {
    "nombre": "Iñaki",
    "edad": 15,
    "nota_media": 7.25,
    "repetidor": False
}

print(estudiante.get("verity", "defecto")) #defecto sale si no existe en lugar de dar error

print("verity" in estudiante) #te dice si existe o no

print(estudiante.keys()) #enseña todas las claves
print(estudiante.values()) #enseña todas los valores de las claves
print(estudiante.items()) #enseña todas las parejas

print(estudiante.pop("edad")) #borra la clave y te da el valor

print(estudiante.clear()) #vacia el diccionario entero
