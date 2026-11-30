import random

def promedio_min_max(lista, i=0, min_val=None, max_val=None):

    if i == len(lista):
        if min_val is None:
            return "No hay múltiplos de 3"
        return (min_val + max_val) / 2

    if lista[i] % 3 == 0:

        if min_val is None or lista[i] < min_val:
            min_val = lista[i]

        if max_val is None or lista[i] > max_val:
            max_val = lista[i]

    return promedio_min_max(lista, i + 1, min_val, max_val)

n = int(input("Ingrese el tamaño del arreglo: "))

arreglo = []

for i in range(n):
    arreglo.append(random.randint(10, 9999))

print("Arreglo:", arreglo)

resultado = promedio_min_max(arreglo)

print("Resultado:", resultado)