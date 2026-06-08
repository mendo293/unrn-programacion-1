archivo_lista = open ("temperaturas.txt", "r")
dicc = {}

for line in archivo_lista:
    line = line.strip()
    ciudad, temperatura = line.split(";")
    if ciudad not in dicc:
        dicc[ciudad] = [temperatura]
    else:
        dicc[ciudad].append(temperatura)
archivo_lista.close()

print(f"Lista de temperaturas {dicc}")