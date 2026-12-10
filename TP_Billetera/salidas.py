from funciones import (
    calcular_edad,
    calcular_total,
    calcular_maximo,
    calcular_minimo,
    calcular_promedio,
    obtener_tipo_transferencia,
)


def mostrar_mensaje(texto: str):
    """Muestra un mensaje cualquiera por pantalla."""
    print(texto)


def mostrar_bienvenida():
    """Muestra el nombre del sistema, su descripción y su objetivo."""
    print("=== Bienvenido a WalletUTN ===")
    print("Una billetera virtual para gestionar tu dinero de forma simple.")
    print("Su objetivo es poder realizar transferencias entre usuarios de forma simple y dinámica.")
    print()


def mostrar_menu_cliente(usuario: dict):
    """Muestra el saludo con nombre, apellido y saldo, y las opciones del menú cliente."""
    print()
    print(f"BIENVENIDO: {usuario['nombre']} {usuario['apellido']}")
    print(f"SU SALDO ACTUAL ES DE: $ {usuario['saldo']:.2f}")
    print("SELECCIONE LAS OPCIONES PARA INTERACTUAR CON EL SISTEMA")
    print()
    print("1. Ver datos personales")
    print("2. Transferir dinero")
    print("3. Ver historial de transferencias")
    print("4. Salir")


def mostrar_menu_administrador(usuario: dict):
    """Muestra el saludo y las opciones del menú administrador."""
    print()
    print(f"BIENVENIDO ADMINISTRADOR: {usuario['nombre_usuario']}")
    print("SELECCIONE LAS OPCIONES PARA INTERACTUAR CON EL SISTEMA")
    print()
    print("1. Agregar usuario")
    print("2. Eliminar usuario")
    print("3. Mostrar las mejores transferencias")
    print("4. Salir")


def mostrar_datos_personales(usuario: dict):
    """Muestra todos los datos del usuario excepto la clave, más su edad calculada."""
    print()
    print("--- DATOS PERSONALES ---")
    for campo in usuario:
        if campo != "clave":
            print(f"{campo}: {usuario[campo]}")
    if "fecha_nacimiento" in usuario:
        print(f"edad: {calcular_edad(usuario['fecha_nacimiento'])}")


def mostrar_transferencia(transferencia: dict):
    """Muestra fecha, CBU de origen, CBU de destino y monto de una transferencia."""
    print(f"Fecha:   {transferencia['fecha']}")
    print(f"Origen:  {transferencia['cbu_origen']}")
    print(f"Destino: {transferencia['cbu_destino']}")
    print(f"Monto:   $ {transferencia['monto']:.2f}")
    print("-" * 40)


def mostrar_transferencia_usuario(transferencia: dict, cbu_usuario: str):
    """Muestra una transferencia indicando si el usuario la envió o la recibió."""
    print(f"Tipo:    {obtener_tipo_transferencia(transferencia, cbu_usuario)}")
    mostrar_transferencia(transferencia)


def mostrar_estadisticas(lista_transferencias: list):
    """Muestra total, monto más alto, monto más bajo y promedio de las transferencias."""
    print(f"Monto total transferido:  $ {calcular_total(lista_transferencias):.2f}")
    print(f"Transferencia más alta:   $ {calcular_maximo(lista_transferencias):.2f}")
    print(f"Transferencia más baja:   $ {calcular_minimo(lista_transferencias):.2f}")
    print(f"Monto promedio:           $ {calcular_promedio(lista_transferencias):.2f}")


def mostrar_historial(lista_filtrada: list, cbu_usuario: str):
    """Muestra el historial de transferencias del usuario y las estadísticas al final."""
    print()
    print("--- HISTORIAL DE TRANSFERENCIAS ---")
    if len(lista_filtrada) == 0:
        print("Todavía no tenés transferencias.")
    else:
        for transferencia in lista_filtrada:
            mostrar_transferencia_usuario(transferencia, cbu_usuario)
        mostrar_estadisticas(lista_filtrada)


def mostrar_top_transferencias(lista_top: list):
    """Muestra la lista de transferencias de mayor monto que recibe."""
    print()
    print("--- MEJORES TRANSFERENCIAS ---")
    if len(lista_top) == 0:
        print("No hay transferencias cargadas.")
    else:
        for transferencia in lista_top:
            mostrar_transferencia(transferencia)
