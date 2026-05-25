
def suma_entre(lista, pi, pf, i=0, sumar=False):

    if i == len(lista):
        return 0

    if lista[i] == pi:
        return suma_entre(lista, pi, pf, i + 1, True)

    if lista[i] == pf:
        return 0

    if sumar:
        return lista[i] + suma_entre(lista, pi, pf, i + 1, True)

    return suma_entre(lista, pi, pf, i + 1, False)


lista = [6, 12, 5, 9]

pi = int(input("Ingrese PI: "))
pf = int(input("Ingrese PF: "))

resultado = suma_entre(lista, pi, pf)

print("Resultado:", resultado)