from datetime import datetime


def separar_campos_csv(linea):
    campos = []
    campo = ""
    posicion = 0
    while posicion < len(linea):
        caracter = linea[posicion]
        if caracter == ",":
            campos.append(campo)
            campo = ""
        elif caracter != "\n" and caracter != "\r":
            campo += caracter
        posicion += 1
    campos.append(campo)
    return campos


def leer_matriz_csv(nombre_archivo):
    matriz = []
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    encabezado = archivo.readline()
    linea = archivo.readline()

    while linea != "":
        campos = separar_campos_csv(linea)
        if len(campos) != 3:
            archivo.close()
            return []

        fila = []
        columna = 0
        while columna < 3:
            texto = campos[columna]
            if len(texto) == 0:
                archivo.close()
                return []
            numero = 0
            posicion = 0
            while posicion < len(texto):
                caracter = texto[posicion]
                if caracter < "0" or caracter > "9":
                    archivo.close()
                    return []
                numero = numero * 10 + (ord(caracter) - ord("0"))
                posicion += 1
            if numero < 1 or numero > 10:
                archivo.close()
                return []
            fila.append(numero)
            columna += 1
        matriz.append(fila)
        linea = archivo.readline()

    archivo.close()

    if len(matriz) != 7:
        return []
    return matriz


def guardar_matriz_csv(matriz):
    fecha = datetime.now().strftime("%d-%m-%Y")
    nombre_archivo = fecha + ".csv"
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    archivo.write("trimestre1,trimestre2,trimestre3\n")

    alumno = 0
    while alumno < len(matriz):
        trimestre = 0
        while trimestre < len(matriz[alumno]):
            archivo.write(str(matriz[alumno][trimestre]))
            if trimestre < len(matriz[alumno]) - 1:
                archivo.write(",")
            trimestre += 1
        archivo.write("\n")
        alumno += 1

    archivo.close()
    return nombre_archivo
