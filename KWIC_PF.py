import threading
import queue

# Filtro: lee las líneas de entrada
def lector(q_out):
    print("Ingresa líneas de texto (doble ENTER para terminar):")
    while True:
        linea = input()
        if linea == "":
            break
        q_out.put(linea)
    q_out.put(None)  # Señal de fin

# Filtro: genera rotaciones circulares
def rotador(q_in, q_out):
    while True:
        linea = q_in.get()
        if linea is None:
            q_out.put(None)
            break
        palabras = linea.split()
        for i in range(len(palabras)):
            rotacion = palabras[i:] + palabras[:i]
            q_out.put(" ".join(rotacion))

# Filtro: ordena las rotaciones
def ordenador(q_in, q_out):
    lista = []
    while True:
        rotacion = q_in.get()
        if rotacion is None:
            break
        lista.append(rotacion)

    # Ordenamiento burbuja
    for i in range(len(lista)):
        for j in range(len(lista)-i-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    for item in lista:
        q_out.put(item)
    q_out.put(None)

# Filtro: imprime resultados
def impresor(q_in):
    while True:
        item = q_in.get()
        if item is None:
            break
        print(item)

# Construcción de tuberías
q1, q2, q3 = queue.Queue(), queue.Queue(), queue.Queue()

t1 = threading.Thread(target=lector, args=(q1,))
t2 = threading.Thread(target=rotador, args=(q1,q2))
t3 = threading.Thread(target=ordenador, args=(q2,q3))
t4 = threading.Thread(target=impresor, args=(q3,))

for t in [t1,t2,t3,t4]:
    t.start()
for t in [t1,t2,t3,t4]:
    t.join()
