codigo = input("Ingrese el codigo de la materia (ejemplo: PROG-101): ")

#Me aseguro de que tenga un sólo guión.
if codigo.count("-") == 1:
    partes = codigo.split("-")
    izquierda = partes [0]
    derecha = partes [1]
#Validamos que la parte derecha sean numeros y la izquierda letras.
    if izquierda.isalpha() and derecha.isdigit():
        codigo_normal = codigo.upper()
        print(f"Código valido: {codigo_normal}")
    else:
        print("El formato es incorrecto. Deben ser letras antes del guión y numeros después.")
else:
    print("El código debe contener un único guión.")