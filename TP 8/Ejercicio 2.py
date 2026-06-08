mediciones = [
    ('temp', 18.5, 'Aula 1'),
    ('humedad', 40, 'Aula 1'),
    ('temp', 21.0, 'Laboratorio'),
    ('presion', 1012, 'Laboratorio'),
    ('humedad', 55, 'Aula 2')
]
mi_ubic = {}
tipo_medicion = set()

for medicion in mediciones:
    tipos_medicion = medicion[0]
    valor_medicion = medicion[1]
    ubicacion_medicion = medicion[2]

    if ubicacion_medicion not in mi_ubic:
        mi_ubic[ubicacion_medicion] = []

    mi_ubic[ubicacion_medicion].append((tipos_medicion, valor_medicion))
    tipo_medicion.add(tipos_medicion)

print('Diccionario Final: ')
print(f'{mi_ubic}\n')
print('Tipos de mediciones encontradas:')
print(f'{tipo_medicion}')
