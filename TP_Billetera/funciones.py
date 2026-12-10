import json
import os
import random
from datetime import datetime
from login import codificar_dato

DIGITOS = "0123456789"
LETRAS_SIMPLES = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETRAS = LETRAS_SIMPLES + "ñÑáéíóúÁÉÍÓÚüÜ"
MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ESPECIALES = "!@#$%^&*()_+-="
TEXTO_MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZÑÁÉÍÓÚÜ"
TEXTO_MINUSCULAS = "abcdefghijklmnopqrstuvwxyzñáéíóúü"


# ---------------------------------------------------------------- JSON
def existe_archivo(ruta: str) -> bool:
    """Indica si el archivo existe en disco.

    Recibe la ruta (str) y devuelve True si existe, False si no.
    """
    return os.path.exists(ruta)


def leer_json(ruta: str) -> list:
    """Lee un archivo JSON y devuelve su contenido como lista.

    Si el archivo no existe devuelve una lista vacía, así el programa no se rompe.
    """
    datos = []
    if existe_archivo(ruta):
        archivo = open(ruta, "r", encoding="utf-8")
        datos = json.load(archivo)
        archivo.close()
    return datos


def guardar_json(ruta: str, datos):
    """Escribe en el archivo JSON indicado todo el contenido de 'datos' (lista o dict)."""
    archivo = open(ruta, "w", encoding="utf-8")
    json.dump(datos, archivo, indent=4, ensure_ascii=False)
    archivo.close()


# ------------------------------------------------- Recorrido de cadenas
def caracter_en_texto(caracter: str, texto: str) -> bool:
    """Devuelve True si el carácter aparece en el texto (recorriéndolo a mano)."""
    encontrado = False
    i = 0
    while i < len(texto) and not encontrado:
        if texto[i] == caracter:
            encontrado = True
        i = i + 1
    return encontrado


def todos_en_texto(texto: str, permitidos: str) -> bool:
    """Devuelve True si todos los caracteres de 'texto' están dentro de 'permitidos'."""
    valido = True
    for caracter in texto:
        if not caracter_en_texto(caracter, permitidos):
            valido = False
    return valido


def contiene_alguno(texto: str, grupo: str) -> bool:
    """Devuelve True si al menos un carácter de 'texto' pertenece a 'grupo'."""
    encontrado = False
    for caracter in texto:
        if caracter_en_texto(caracter, grupo):
            encontrado = True
    return encontrado


def contar_caracter(texto: str, buscado: str) -> int:
    """Cuenta cuántas veces aparece el carácter 'buscado' en el texto."""
    cantidad = 0
    for caracter in texto:
        if caracter == buscado:
            cantidad = cantidad + 1
    return cantidad


def convertir_caracter_a_minuscula(caracter: str) -> str:
    """Convierte un carácter a minúscula (si es letra mayúscula), sin usar métodos de str."""
    resultado = caracter
    i = 0
    encontrado = False
    while i < len(TEXTO_MAYUSCULAS) and not encontrado:
        if TEXTO_MAYUSCULAS[i] == caracter:
            resultado = TEXTO_MINUSCULAS[i]
            encontrado = True
        i = i + 1
    return resultado


def armar_nombre_archivo_eliminado(usuario: dict) -> str:
    """Arma el nombre del archivo de respaldo de un usuario eliminado (ej: juan_perez.json)."""
    texto = usuario["nombre"] + "_" + usuario["apellido"]
    nombre_archivo = ""
    for caracter in texto:
        if caracter == " ":
            nombre_archivo = nombre_archivo + "_"
        else:
            nombre_archivo = nombre_archivo + convertir_caracter_a_minuscula(caracter)
    return nombre_archivo + ".json"


# ---------------------------------------------------------------- Fechas
def es_bisiesto(anio: int) -> bool:
    """Devuelve True si el año es bisiesto."""
    resultado = False
    if anio % 400 == 0:
        resultado = True
    elif anio % 100 == 0:
        resultado = False
    elif anio % 4 == 0:
        resultado = True
    return resultado


def dias_del_mes(mes: int, anio: int) -> int:
    """Devuelve la cantidad de días que tiene el mes en ese año."""
    dias = 31
    if mes == 4 or mes == 6 or mes == 9 or mes == 11:
        dias = 30
    if mes == 2:
        dias = 28
        if es_bisiesto(anio):
            dias = 29
    return dias


def calcular_edad(fecha_nacimiento: str) -> int:
    """Calcula la edad a la fecha de hoy.

    Recibe la fecha de nacimiento como str 'DD-MM-YYYY' y devuelve la edad en años.
    """
    hoy = datetime.now()
    dia = int(fecha_nacimiento[0:2])
    mes = int(fecha_nacimiento[3:5])
    anio = int(fecha_nacimiento[6:10])
    edad = hoy.year - anio
    if hoy.month < mes:
        edad = edad - 1
    if hoy.month == mes and hoy.day < dia:
        edad = edad - 1
    return edad


def obtener_fecha_actual() -> str:
    """Devuelve la fecha y hora actual como str con formato 'DD-MM-YYYY HH:MM:SS'."""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# ------------------------------------------------------------- Búsquedas
def buscar_indice_por_campo(lista: list, campo: str, valor: str) -> int:
    """Busca en una lista de diccionarios el primero cuyo 'campo' sea igual a 'valor'.

    Devuelve su índice, o -1 si no hay ninguno (los diccionarios sin ese campo se ignoran).
    """
    indice = -1
    i = 0
    while i < len(lista) and indice == -1:
        if campo in lista[i] and lista[i][campo] == valor:
            indice = i
        i = i + 1
    return indice


def existe_valor(lista: list, campo: str, valor: str) -> bool:
    """Devuelve True si algún diccionario de la lista tiene ese valor en ese campo."""
    return buscar_indice_por_campo(lista, campo, valor) != -1


def buscar_indice_cliente(lista_usuarios: list, nombre_usuario: str) -> int:
    """Devuelve el índice del usuario de rol 'cliente' con ese nombre de usuario, o -1."""
    indice = -1
    i = 0
    while i < len(lista_usuarios) and indice == -1:
        usuario = lista_usuarios[i]
        if usuario["nombre_usuario"] == nombre_usuario and usuario["rol"] == "cliente":
            indice = i
        i = i + 1
    return indice


# ------------------------------------------------------------- Usuarios
def generar_cbu(lista_usuarios: list) -> str:
    """Genera un CBU de 22 dígitos que empieza con 0 y que no existe en la lista de usuarios."""
    cbu_nuevo = ""
    repetido = True
    while repetido:
        cbu_nuevo = "0"
        for i in range(21):
            cbu_nuevo = cbu_nuevo + str(random.randint(0, 9))
        repetido = existe_valor(lista_usuarios, "cbu", cbu_nuevo)
    return cbu_nuevo


def crear_cliente(nombre_usuario: str, clave: str, saldo: float, cbu: str, alias: str,
                  nombre: str, apellido: str, dni: int, fecha_nacimiento: str) -> dict:
    """Arma el diccionario de un cliente. La clave se guarda hasheada con codificar_dato()."""
    cliente = {
        "nombre_usuario": nombre_usuario,
        "clave": codificar_dato(clave),
        "saldo": saldo,
        "cbu": cbu,
        "alias": alias,
        "nombre": nombre,
        "apellido": apellido,
        "dni": dni,
        "fecha_nacimiento": fecha_nacimiento,
        "rol": "cliente",
    }
    return cliente


# --------------------------------------------------------- Transferencias
def crear_transferencia(cbu_origen: str, cbu_destino: str, monto: float) -> dict:
    """Arma el diccionario de una transferencia con la fecha y hora actuales."""
    transferencia = {
        "cbu_origen": cbu_origen,
        "cbu_destino": cbu_destino,
        "monto": monto,
        "fecha": obtener_fecha_actual(),
    }
    return transferencia


def aplicar_transferencia(lista_usuarios: list, lista_transferencias: list, usuario: dict,
                          indice_destino: int, monto: float):
    """Descuenta el monto al usuario origen, se lo suma al destino y registra la transferencia.

    Modifica las listas y diccionarios en memoria; guardar en archivo queda a cargo del que llama.
    """
    destino = lista_usuarios[indice_destino]
    transferencia = crear_transferencia(usuario["cbu"], destino["cbu"], monto)
    usuario["saldo"] = usuario["saldo"] - monto
    destino["saldo"] = destino["saldo"] + monto
    lista_transferencias.append(transferencia)


def filtrar_transferencias_usuario(lista_transferencias: list, cbu: str) -> list:
    """Devuelve las transferencias donde el CBU participó, ya sea enviando o recibiendo."""
    filtradas = []
    for transferencia in lista_transferencias:
        if transferencia["cbu_origen"] == cbu or transferencia["cbu_destino"] == cbu:
            filtradas.append(transferencia)
    return filtradas


def obtener_tipo_transferencia(transferencia: dict, cbu: str) -> str:
    """Devuelve 'ENVIADA' si el CBU es el origen de la transferencia, o 'RECIBIDA' si no."""
    tipo = "RECIBIDA"
    if transferencia["cbu_origen"] == cbu:
        tipo = "ENVIADA"
    return tipo


# ----------------------------------------------------------- Estadísticas
def calcular_total(lista_transferencias: list) -> float:
    """Devuelve la suma de los montos de todas las transferencias."""
    total = 0
    for transferencia in lista_transferencias:
        total = total + transferencia["monto"]
    return total


def calcular_maximo(lista_transferencias: list) -> float:
    """Devuelve el monto más alto de la lista (0 si está vacía)."""
    maximo = 0
    if len(lista_transferencias) > 0:
        maximo = lista_transferencias[0]["monto"]
        for transferencia in lista_transferencias:
            if transferencia["monto"] > maximo:
                maximo = transferencia["monto"]
    return maximo


def calcular_minimo(lista_transferencias: list) -> float:
    """Devuelve el monto más bajo de la lista (0 si está vacía)."""
    minimo = 0
    if len(lista_transferencias) > 0:
        minimo = lista_transferencias[0]["monto"]
        for transferencia in lista_transferencias:
            if transferencia["monto"] < minimo:
                minimo = transferencia["monto"]
    return minimo


def calcular_promedio(lista_transferencias: list) -> float:
    """Devuelve el monto promedio por transferencia (0 si la lista está vacía)."""
    promedio = 0
    if len(lista_transferencias) > 0:
        promedio = calcular_total(lista_transferencias) / len(lista_transferencias)
    return promedio


# ------------------------------------------------------------ Ordenamiento
def ordenar_por_monto_desc(lista_transferencias: list) -> list:
    """Devuelve una copia de la lista ordenada de mayor a menor monto (burbujeo)."""
    ordenada = lista_transferencias.copy()
    cantidad = len(ordenada)
    for i in range(cantidad - 1):
        for j in range(cantidad - 1 - i):
            if ordenada[j]["monto"] < ordenada[j + 1]["monto"]:
                auxiliar = ordenada[j]
                ordenada[j] = ordenada[j + 1]
                ordenada[j + 1] = auxiliar
    return ordenada


def obtener_top_transferencias(lista_transferencias: list, cantidad: int) -> list:
    """Devuelve las 'cantidad' transferencias de mayor monto (o menos si no hay tantas)."""
    ordenada = ordenar_por_monto_desc(lista_transferencias)
    limite = cantidad
    if len(ordenada) < cantidad:
        limite = len(ordenada)
    top = []
    for i in range(limite):
        top.append(ordenada[i])
    return top
