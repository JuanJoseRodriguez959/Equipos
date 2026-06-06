import csv

# ── Funciones /////////////////////////////////////

def calcularPuntos(equipo):
    return equipo["ganados"] * 3 + equipo["empatados"] * 1

def liderTabla(dictEquipos):
    nombreLider = None
    maxPuntos = -1
    for nombre, datos in dictEquipos.items():
        puntos = calcularPuntos(datos)
        if puntos > maxPuntos:
            maxPuntos = puntos
            nombreLider = nombre
    return nombreLider

# ── Lectura del CSV de entrada /////////////////////////////////

dictEquipos = {}
with open("input/equiposChampions.csv", "r") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        print(fila)
        dictEquipos[fila["equipo"]] = {
            "ganados":       int(fila["ganados"]),
            "empatados":     int(fila["empatados"]),
            "perdidos":      int(fila["perdidos"]),
            "goles_favor":   int(fila["goles_favor"]),
            "goles_contra":  int(fila["goles_contra"])
        }

# ── Calcular puntos y diferencia de goles para cada equipo /////////////////////////////////////

for nombre, datos in dictEquipos.items():
    datos["puntos"]           = calcularPuntos(datos)
    datos["diferencia_goles"] = datos["goles_favor"] - datos["goles_contra"]

# ── Ordenar por puntos (de mayor a menor) y asignar posición /////////////////////////

nombresOrdenados = sorted(dictEquipos, key=lambda n: dictEquipos[n]["puntos"], reverse=True)

posicion = 1
for nombre in nombresOrdenados:
    dictEquipos[nombre]["posicion"] = posicion
    posicion += 1

# ── Líder de la tabla /////////////////////////////////////////////////////////////////////

nombreLider = liderTabla(dictEquipos)
datosLider  = dictEquipos[nombreLider]

print("\n=== LÍDER DE LA TABLA ===")
print(nombreLider, datosLider)

# ── Escritura del CSV de salida //////////////////////////////////////////////////////////

with open("output/championsSalida.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)

    escritor.writerow(
        ["posicion", "equipo", "ganados", "empatados", "perdidos",
         "goles_favor", "goles_contra", "puntos", "diferencia_goles"]
    )

    for nombre in nombresOrdenados:
        datos = dictEquipos[nombre]
        print(nombre, datos)
        escritor.writerow(
            [datos["posicion"], nombre, datos["ganados"], datos["empatados"],
             datos["perdidos"], datos["goles_favor"], datos["goles_contra"],
             datos["puntos"], datos["diferencia_goles"]]
        )

print("\nArchivo 'output/championsSalida.csv' generado correctamente.")
