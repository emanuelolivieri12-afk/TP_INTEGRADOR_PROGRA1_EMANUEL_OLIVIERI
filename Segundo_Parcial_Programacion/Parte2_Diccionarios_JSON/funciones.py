def filtrar_por_plan(alumnos, plan_buscado):
    encontrados = []
    indice = 0
    while indice < len(alumnos):
        if alumnos[indice]["plan"] == plan_buscado:
            encontrados.append(alumnos[indice])
        indice += 1
    return encontrados


def filtrar_egresados_antes_de_2000(alumnos):
    encontrados = []
    indice = 0
    while indice < len(alumnos):
        if alumnos[indice]["egreso"] < 2000:
            encontrados.append(alumnos[indice])
        indice += 1
    return encontrados


def filtrar_salon_fama(alumnos):
    encontrados = []
    indice = 0
    while indice < len(alumnos):
        if alumnos[indice]["nota_promedio"] > 9:
            encontrados.append(alumnos[indice])
        indice += 1
    return encontrados


def calcular_promedio_general(alumnos):
    if len(alumnos) == 0:
        return 0

    acumulador = 0
    indice = 0
    while indice < len(alumnos):
        acumulador += alumnos[indice]["nota_promedio"]
        indice += 1
    return acumulador / len(alumnos)


def ordenar_por_apellido(alumnos):
    # Burbuja: compara apellidos contiguos e intercambia si estan fuera de orden.
    ordenados = []
    indice = 0
    while indice < len(alumnos):
        ordenados.append(alumnos[indice])
        indice += 1

    limite = len(ordenados) - 1
    while limite > 0:
        posicion = 0
        hubo_intercambio = False
        while posicion < limite:
            if ordenados[posicion]["apellido"] > ordenados[posicion + 1]["apellido"]:
                auxiliar = ordenados[posicion]
                ordenados[posicion] = ordenados[posicion + 1]
                ordenados[posicion + 1] = auxiliar
                hubo_intercambio = True
            posicion += 1
        if not hubo_intercambio:
            limite = 0
        else:
            limite -= 1
    return ordenados
