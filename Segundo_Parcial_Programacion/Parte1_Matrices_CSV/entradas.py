def convertir_a_entero(texto):
    """Convierte texto a entero sin usar metodos de cadenas."""
    if len(texto) == 0:
        return None

    posicion = 0
    signo = 1
    if texto[0] == "-":
        signo = -1
        posicion = 1

    if posicion == len(texto):
        return None

    numero = 0
    while posicion < len(texto):
        caracter = texto[posicion]
        if caracter < "0" or caracter > "9":
            return None
        numero = numero * 10 + (ord(caracter) - ord("0"))
        posicion += 1

    return numero * signo


def pedir_entero(mensaje):
    valor = convertir_a_entero(input(mensaje))
    while valor is None:
        print("Ingreso invalido. Debe ingresar un numero entero.")
        valor = convertir_a_entero(input(mensaje))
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
