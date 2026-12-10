from funciones import (
    DIGITOS,
    LETRAS,
    LETRAS_SIMPLES,
    MAYUSCULAS,
    ESPECIALES,
    todos_en_texto,
    contiene_alguno,
    contar_caracter,
    existe_valor,
    dias_del_mes,
    calcular_edad,
)
from salidas import mostrar_mensaje


# ------------------------------------------------------------ Validaciones
def es_entero_texto(texto: str) -> bool:
    """Devuelve True si el texto no está vacío y tiene solo dígitos."""
    return len(texto) > 0 and todos_en_texto(texto, DIGITOS)


def es_decimal_texto(texto: str) -> bool:
    """Devuelve True si el texto es un número no negativo, con a lo sumo un punto decimal."""
    valido = False
    if len(texto) > 0 and todos_en_texto(texto, DIGITOS + "."):
        if contar_caracter(texto, ".") <= 1 and texto[0] != "." and texto[len(texto) - 1] != ".":
            valido = True
    return valido


def validar_nombre_usuario(texto: str) -> bool:
    """Devuelve True si el nombre de usuario tiene al menos 6 caracteres."""
    return len(texto) >= 6


def validar_clave(texto: str) -> bool:
    """Devuelve True si la clave tiene 6 a 18 caracteres, una mayúscula y un carácter especial."""
    valida = False
    if len(texto) >= 6 and len(texto) <= 18:
        if contiene_alguno(texto, MAYUSCULAS) and contiene_alguno(texto, ESPECIALES):
            valida = True
    return valida


def validar_alias(texto: str) -> bool:
    """Devuelve True si el alias tiene 6 a 16 caracteres: letras, puntos, guiones y guion bajo."""
    valido = False
    if len(texto) >= 6 and len(texto) <= 16:
        if todos_en_texto(texto, LETRAS_SIMPLES + ".-_"):
            valido = True
    return valido


def validar_nombre_persona(texto: str) -> bool:
    """Devuelve True si el nombre o apellido tiene 3 a 20 caracteres: solo letras y espacios."""
    valido = False
    if len(texto) >= 3 and len(texto) <= 20:
        if todos_en_texto(texto, LETRAS + " ") and contiene_alguno(texto, LETRAS):
            valido = True
    return valido


def validar_dni(texto: str) -> bool:
    """Devuelve True si el DNI tiene 7 u 8 cifras numéricas."""
    return es_entero_texto(texto) and len(texto) >= 7 and len(texto) <= 8


def validar_formato_fecha(texto: str) -> bool:
    """Devuelve True si el texto tiene la forma DD-MM-YYYY con números y guiones en su lugar."""
    valido = False
    if len(texto) == 10 and texto[2] == "-" and texto[5] == "-":
        if es_entero_texto(texto[0:2]) and es_entero_texto(texto[3:5]) and es_entero_texto(texto[6:10]):
            valido = True
    return valido


def validar_dia_mes_anio(texto: str) -> bool:
    """Devuelve True si el día, mes y año de un texto DD-MM-YYYY existen en el calendario."""
    dia = int(texto[0:2])
    mes = int(texto[3:5])
    anio = int(texto[6:10])
    return mes >= 1 and mes <= 12 and dia >= 1 and dia <= dias_del_mes(mes, anio)


def validar_fecha_nacimiento(texto: str) -> bool:
    """Devuelve True si es una fecha DD-MM-YYYY real y la edad resultante está entre 18 y 120."""
    valida = False
    if validar_formato_fecha(texto) and validar_dia_mes_anio(texto):
        edad = calcular_edad(texto)
        if edad >= 18 and edad <= 120:
            valida = True
    return valida


def es_respuesta_si(texto: str) -> bool:
    """Devuelve True si el texto es una forma de decir sí (s, si, S, Si, SI)."""
    return texto == "s" or texto == "S" or texto == "si" or texto == "Si" or texto == "SI" or texto == "sI"


def es_respuesta_no(texto: str) -> bool:
    """Devuelve True si el texto es una forma de decir no (n, no, N, No, NO)."""
    return texto == "n" or texto == "N" or texto == "no" or texto == "No" or texto == "NO" or texto == "nO"


# ------------------------------------------------------------------ Inputs
def pedir_opcion(minimo: int, maximo: int) -> int:
    """Pide una opción de menú hasta que sea un número entre 'minimo' y 'maximo'."""
    opcion = 0
    valida = False
    while not valida:
        texto = input("Su opción: ")
        if es_entero_texto(texto) and int(texto) >= minimo and int(texto) <= maximo:
            opcion = int(texto)
            valida = True
        else:
            mostrar_mensaje(f"Opción inválida. Ingresá un número entre {minimo} y {maximo}.")
    return opcion


def pedir_confirmacion(mensaje: str) -> bool:
    """Pregunta sí/no hasta recibir una respuesta válida. Devuelve True si confirmó."""
    confirmado = False
    respuesta_valida = False
    while not respuesta_valida:
        texto = input(mensaje)
        if es_respuesta_si(texto):
            confirmado = True
            respuesta_valida = True
        elif es_respuesta_no(texto):
            respuesta_valida = True
        else:
            mostrar_mensaje("Respuesta inválida. Ingresá s o n.")
    return confirmado


def pedir_nombre_usuario(mensaje: str) -> str:
    """Pide un nombre de usuario hasta que tenga al menos 6 caracteres."""
    texto = input(mensaje)
    while not validar_nombre_usuario(texto):
        mostrar_mensaje("El nombre de usuario debe tener al menos 6 caracteres.")
        texto = input(mensaje)
    return texto


def pedir_nombre_usuario_nuevo(lista_usuarios: list) -> str:
    """Pide un nombre de usuario válido que todavía no exista en la lista de usuarios."""
    texto = pedir_nombre_usuario("Nombre de usuario: ")
    while existe_valor(lista_usuarios, "nombre_usuario", texto):
        mostrar_mensaje("Ese nombre de usuario ya existe.")
        texto = pedir_nombre_usuario("Nombre de usuario: ")
    return texto


def pedir_clave() -> str:
    """Pide una clave hasta que cumpla las reglas de validar_clave()."""
    texto = input("Clave: ")
    while not validar_clave(texto):
        mostrar_mensaje("La clave debe tener entre 6 y 18 caracteres, una mayúscula y un carácter especial (!@#$%^&*()_+-=).")
        texto = input("Clave: ")
    return texto


def pedir_saldo() -> float:
    """Pide el saldo inicial hasta que sea un número no negativo."""
    texto = input("Saldo inicial: ")
    while not es_decimal_texto(texto):
        mostrar_mensaje("Saldo inválido. Solo números (ej: 1500.50), sin negativos.")
        texto = input("Saldo inicial: ")
    return float(texto)


def pedir_alias(mensaje: str) -> str:
    """Pide un alias hasta que cumpla las reglas de validar_alias()."""
    texto = input(mensaje)
    while not validar_alias(texto):
        mostrar_mensaje("El alias debe tener entre 6 y 16 caracteres (letras, puntos, guiones y guion bajo).")
        texto = input(mensaje)
    return texto


def pedir_alias_nuevo(lista_usuarios: list) -> str:
    """Pide un alias válido que todavía no exista en la lista de usuarios."""
    texto = pedir_alias("Alias: ")
    while existe_valor(lista_usuarios, "alias", texto):
        mostrar_mensaje("Ese alias ya existe.")
        texto = pedir_alias("Alias: ")
    return texto


def pedir_nombre_persona(mensaje: str) -> str:
    """Pide un nombre o apellido (3 a 20 caracteres, solo letras y espacios)."""
    texto = input(mensaje)
    while not validar_nombre_persona(texto):
        mostrar_mensaje("Debe tener entre 3 y 20 caracteres, solo letras y espacios.")
        texto = input(mensaje)
    return texto


def pedir_dni() -> int:
    """Pide el DNI hasta que tenga 7 u 8 cifras numéricas y lo devuelve como int."""
    texto = input("DNI: ")
    while not validar_dni(texto):
        mostrar_mensaje("El DNI debe tener 7 u 8 cifras numéricas.")
        texto = input("DNI: ")
    return int(texto)


def pedir_fecha_nacimiento() -> str:
    """Pide la fecha de nacimiento hasta que sea válida (DD-MM-YYYY, edad entre 18 y 120)."""
    texto = input("Fecha de nacimiento (DD-MM-YYYY): ")
    while not validar_fecha_nacimiento(texto):
        mostrar_mensaje("Fecha inválida o edad fuera del rango 18-120. Formato: DD-MM-YYYY.")
        texto = input("Fecha de nacimiento (DD-MM-YYYY): ")
    return texto


def pedir_monto(saldo_disponible: float) -> float:
    """Pide un monto mayor a 0 que no supere el saldo disponible."""
    monto = 0
    valido = False
    while not valido:
        texto = input("Monto a transferir: ")
        if not es_decimal_texto(texto):
            mostrar_mensaje("Monto inválido. Ingresá solo números.")
        elif float(texto) <= 0:
            mostrar_mensaje("El monto debe ser mayor a 0.")
        elif float(texto) > saldo_disponible:
            mostrar_mensaje("El monto supera tu saldo disponible.")
        else:
            monto = float(texto)
            valido = True
    return monto
