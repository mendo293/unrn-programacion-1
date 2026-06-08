nombres = []

while len(nombres) < 4:
    name = input("Ingrese el nombre: ")
    name_normal = name.strip().capitalize()

    if name.isalpha and name != "":
        nombres.append(name)

archivo = open("alumnos.txt", "w")

for name in nombres:
    archivo.write(f"{name} \n")
archivo.close()