class Lector:
    def leer(self):
        lineas = []
        print("Ingresa líneas de texto (doble ENTER para terminar):")
        while True:
            linea = input()
            if linea == "":
                break
            lineas.append(linea)
        return lineas

class Rotador:
    def rotar(self, lineas):
        rotaciones = []
        for linea in lineas:
            palabras = linea.split()
            for i in range(len(palabras)):
                rotacion = palabras[i:] + palabras[:i]
                rotaciones.append(" ".join(rotacion))
        return rotaciones

class Ordenador:
    def ordenar(self, rotaciones):
        # Ordenamiento burbuja
        lista = rotaciones[:]
        for i in range(len(lista)):
            for j in range(len(lista)-i-1):
                if lista[j] > lista[j+1]:
                    lista[j], lista[j+1] = lista[j+1], lista[j]
        return lista

class Impresor:
    def imprimir(self, lista):
        for item in lista:
            print(item)

# Master Control
if __name__ == "__main__":
    lector = Lector()
    rotador = Rotador()
    ordenador = Ordenador()
    impresor = Impresor()

    lineas = lector.leer()
    rotaciones = rotador.rotar(lineas)
    ordenadas = ordenador.ordenar(rotaciones)
    impresor.imprimir(ordenadas)
