Ejercicio 5 — Interpretación de código

```python
def limpiar(texto):
    return texto.strip().capitalize()

def es_valido(nombre):
    if len(nombre) >= 3:
        return True
    return False

nombres = [" bart ", "ED", " walter", "rick "]
validos = []

for nombre in nombres:
    nombre_limpio = limpiar(nombre)

    if es_valido(nombre_limpio):
        validos.append(nombre_limpio)

print(validos)
```

¿Qué hace el programa?
El programa toma una lista de nombres, los limpia eliminando espacios y corrigiendo mayusculas. Luego filtra los que tienen 3 caracteres o mas los nombres que cumplan con esta condicion los guarda en una nueva lista.

¿Qué hace la función limpiar?
La funcion recibe un texto y con Strip() elimina los espacios en blanco del principio y el final. Luego, con Capitalize() transforma la primera letra del texto en mayuscula y convierte las demas en minuscula.

¿Qué hace la función es_valido?
La funcion recibe el nombre ya limpio y verifica si su longitud mide 3 caracteres o mas, de serlo la funcion te devuelve el valor True. De lo contrario, si tiene menos de 3 caracteres, devuelve False

¿Qué nombres quedan almacenados en validos?
 Los nombres que quedan almcaenados son "Bart", "Walter" y "Rick" ya que tienen 3 o mas letras, en cambio, "Ed" al tener 2 letras no queda almacenado en la nueva lista.

¿Qué imprime el programa al finalizar?
El programa al final imprime la nueva lista: ['Bart', 'Walter', 'Rick']
