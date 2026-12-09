def convertir_a_entero(texto):
    """Devuelve el numero y un indicador de validez."""
    if len(texto) == 0:
        return 0, False

    posicion = 0
    signo = 1
    if texto[0] == "-":
        signo = -1
        posicion = 1

    if posicion == len(texto):
        return 0, False

    numero = 0
    while posicion < len(texto):
        caracter = texto[posicion]
        if caracter < "0" or caracter > "9":
            return 0, False
        numero = numero * 10 + (ord(caracter) - ord("0"))
        posicion += 1

    return numero * signo, True


def pedir_entero(mensaje):
    valor, valido = convertir_a_entero(input(mensaje))
    while not valido:
        print("Ingreso invalido. Debe ingresar un numero entero.")
        valor, valido = convertir_a_entero(input(mensaje))
    return valor


def pedir_nota(mensaje):
    nota = pedir_entero(mensaje)
    while nota < 1 or nota > 10:
        print("La nota debe estar entre 1 y 10.")
        nota = pedir_entero(mensaje)
    return nota


def cargar_matriz_manual():
    matriz = []
    alumno = 0
    while alumno < 7:
        fila = []
        trimestre = 0
        print("\nAlumno", alumno + 1)
        while trimestre < 3:
            nota = pedir_nota("Nota del trimestre " + str(trimestre + 1) + ": ")
            fila.append(nota)
            trimestre += 1
        matriz.append(fila)
        alumno += 1
    return matriz
