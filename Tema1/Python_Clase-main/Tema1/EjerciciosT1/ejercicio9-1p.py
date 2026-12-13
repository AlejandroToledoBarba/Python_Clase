notas_clase = [6, 7, 5, 6, 7, 8, 9, 2, 7, 9, 6, 5, 4, 3, 5, 6, 7, 8, 9, 0, 8, 7, 6, 5, 4, 3, 4, 6, 8, 9, 0, 8, 7, 5, 4, 1]
veces = {}

for n in notas_clase:
    if n in veces:
        veces[n] += 1
    else:
        veces[n] = 1

print(veces)