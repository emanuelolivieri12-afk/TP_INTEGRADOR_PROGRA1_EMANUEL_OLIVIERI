def obtener_desaprobados(matriz):
    resultados = []
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        tiene_desaprobacion = False
        while trimestre < len(matriz[alumno]):
            if matriz[alumno][trimestre] < 7:
                tiene_desaprobacion = True
            trimestre += 1
        if tiene_desaprobacion:
            resultados.append(alumno)
        alumno += 1
    return resultados


def obtener_aplazos(matriz):
    resultados = []
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        tiene_aplazo = False
        while trimestre < len(matriz[alumno]):
            if matriz[alumno][trimestre] < 4:
                tiene_aplazo = True
            trimestre += 1
        if tiene_aplazo:
            resultados.append(alumno)
        alumno += 1
    return resultados


def calcular_porcentaje_rango(matriz, minimo, maximo):
    """Calcula el porcentaje de alumnos cuyas tres notas estan en el rango."""
    cantidad = 0
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        dentro_del_rango = True
        while trimestre < len(matriz[alumno]):
            nota = matriz[alumno][trimestre]
            if nota < minimo or nota > maximo:
                dentro_del_rango = False
            trimestre += 1
        if dentro_del_rango:
            cantidad += 1
        alumno += 1

    if len(matriz) == 0:
        return 0
    return cantidad * 100 / len(matriz)


def obtener_sumas_trimestres(matriz):
    sumas = [0, 0, 0]
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        while trimestre < 3:
            sumas[trimestre] += matriz[alumno][trimestre]
            trimestre += 1
        alumno += 1
    return sumas


def obtener_promedios_trimestres(matriz):
    promedios = []
    if len(matriz) == 0:
        return promedios

    sumas = obtener_sumas_trimestres(matriz)
    trimestre = 0
    while trimestre < 3:
        promedios.append(sumas[trimestre] / len(matriz))
        trimestre += 1
    return promedios


def obtener_mayor_promedio(promedios):
    if len(promedios) == 0:
        return 0

    mayor = promedios[0]
    trimestre = 1
    while trimestre < len(promedios):
        if promedios[trimestre] > mayor:
            mayor = promedios[trimestre]
        trimestre += 1
    return mayor


def obtener_mejores_trimestres(promedios):
    mejores = []
    if len(promedios) == 0:
        return mejores

    mayor = obtener_mayor_promedio(promedios)
    trimestre = 0
    while trimestre < len(promedios):
        if promedios[trimestre] == mayor:
            mejores.append(trimestre + 1)
        trimestre += 1
    return mejores


def mejores_trimestres(matriz):
    promedios = obtener_promedios_trimestres(matriz)
    mejores = obtener_mejores_trimestres(promedios)
    return mejores, promedios
