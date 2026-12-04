def mostrar_alumnos(alumnos, titulo):
    print("\n" + titulo)
    if len(alumnos) == 0:
        print("No se encontraron alumnos.")
        return

    indice = 0
    while indice < len(alumnos):
        alumno = alumnos[indice]
        print("Legajo:", alumno["legajo"])
        print("Nombre y apellido:", alumno["nombre"], alumno["apellido"])
        print("Egreso:", alumno["egreso"])
        print("Plan:", alumno["plan"])
        print("Nota promedio:", alumno["nota_promedio"])
        print("------------------------------")
        indice += 1


def mostrar_promedio_general(alumnos):
    if len(alumnos) == 0:
        print("No hay alumnos para calcular el promedio.")
        return

    acumulador = 0
    indice = 0
    while indice < len(alumnos):
        acumulador += alumnos[indice]["nota_promedio"]
        indice += 1
    print("Nota promedio general:", round(acumulador / len(alumnos), 2))
