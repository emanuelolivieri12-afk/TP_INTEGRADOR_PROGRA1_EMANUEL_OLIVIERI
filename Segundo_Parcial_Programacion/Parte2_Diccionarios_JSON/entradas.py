def convertir_a_entero(texto):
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
        print("Ingreso invalido. Ingrese un numero entero.")
        valor = convertir_a_entero(input(mensaje))
    return valor
