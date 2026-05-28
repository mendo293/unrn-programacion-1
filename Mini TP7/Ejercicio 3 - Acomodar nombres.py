nombres = [" mara ", "TOMAS", "  luCIA", "mARcos  ", " SOFIA "]

nombres_bien = [] #Una variable para pedirle al programa que los escriba bien
for nombre in nombres:
    nombre_limpio = nombre.strip().capitalize()
    nombres_bien.append(nombre_limpio)
    
print(nombres_bien)