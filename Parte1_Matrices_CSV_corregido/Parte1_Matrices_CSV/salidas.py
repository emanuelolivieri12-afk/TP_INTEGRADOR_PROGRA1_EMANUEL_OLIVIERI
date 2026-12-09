def mostrar_alumnos(matriz, indices, titulo):
    print("\n" + titulo)
    if len(indices) == 0:
        print("No se encontraron alumnos.")
        return

    posicion = 0
    while posicion < len(indices):
        alumno = indices[posicion]
        print("Alumno", alumno + 1, ":", matriz[alumno])
        posicion += 1


def mostrar_porcentajes(porcentaje_aprobados, porcentaje_desaprobados):
    print("\nPorcentaje de alumnos aprobados:", round(porcentaje_aprobados, 2), "%")
    print("Porcentaje de alumnos desaprobados:", round(porcentaje_desaprobados, 2), "%")


def mostrar_promedios(mejores, promedios):
    print("\nPromedio del trimestre 1:", round(promedios[0], 2))
    print("Promedio del trimestre 2:", round(promedios[1], 2))
    print("Promedio del trimestre 3:", round(promedios[2], 2))
    print("Trimestre/s con mejor promedio:", mejores)
