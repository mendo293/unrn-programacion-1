edad_in = input("Ingrese su edad: ")
edad_limpio = edad_in.strip()

if edad_limpio.isnumeric():
    edad = int(edad_limpio)
    if edad >= 0 and edad <= 120:
        print(f"Edad registrada: {edad}")
    else:
        print("Ingrese una edad en el rango de 0 a 120 años.")
else:
    print("Ingrese la edad expresada en numeros.")