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


def calcular_porcentajes(matriz):
    aprobados = 0
    desaprobados = 0
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        aprobado = True
        while trimestre < len(matriz[alumno]):
            if matriz[alumno][trimestre] < 7:
                aprobado = False
            trimestre += 1
        if aprobado:
            aprobados += 1
        else:
            desaprobados += 1
        alumno += 1

    total = len(matriz)
    if total == 0:
        return 0, 0
    return (aprobados * 100 / total), (desaprobados * 100 / total)


def mejores_trimestres(matriz):
    if len(matriz) == 0:
        return [], []

    sumas = [0, 0, 0]
    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        while trimestre < 3:
            sumas[trimestre] += matriz[alumno][trimestre]
            trimestre += 1
        alumno += 1

    promedios = []
    trimestre = 0
    while trimestre < 3:
        promedios.append(sumas[trimestre] / len(matriz))
        trimestre += 1

    mayor = promedios[0]
    trimestre = 1
    while trimestre < len(promedios):
        if promedios[trimestre] > mayor:
            mayor = promedios[trimestre]
        trimestre += 1

    mejores = []
    trimestre = 0
    while trimestre < len(promedios):
        if promedios[trimestre] == mayor:
            mejores.append(trimestre + 1)
        trimestre += 1
    return mejores, promedios
