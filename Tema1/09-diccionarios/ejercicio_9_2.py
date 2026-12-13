# Python de Cero a Experto · 2º SMR (módulo optativo)
# 9. Diccionarios · Ejercicio 9.2 (solución)

notas = {'Mikel': 3, 'Ane': 8, 'Amaia': 12, 'Unai': 5, 'Jon': 8, 'Ainhoa': 7, 'Maite': 5}
valores = []

for v in notas.values():        #for v significa para los valores
    if v not in valores:        #el if para que no se repitan valores que ya estan
        valores.append(v)       #añade elementos al final de la lista

print(valores)
