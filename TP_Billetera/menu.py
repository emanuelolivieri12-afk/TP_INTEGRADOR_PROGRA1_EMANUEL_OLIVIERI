from funciones import (
    guardar_json,
    buscar_indice_por_campo,
    buscar_indice_cliente,
    generar_cbu,
    crear_cliente,
    aplicar_transferencia,
    filtrar_transferencias_usuario,
    obtener_top_transferencias,
    armar_nombre_archivo_eliminado,
)
from entradas import (
    pedir_opcion,
    pedir_confirmacion,
    pedir_nombre_usuario,
    pedir_nombre_usuario_nuevo,
    pedir_clave,
    pedir_saldo,
    pedir_alias,
    pedir_alias_nuevo,
    pedir_nombre_persona,
    pedir_dni,
    pedir_fecha_nacimiento,
    pedir_monto,
)
from salidas import (
    mostrar_mensaje,
    mostrar_menu_cliente,
    mostrar_menu_administrador,
    mostrar_datos_personales,
    mostrar_historial,
    mostrar_top_transferencias,
)

RUTA_USUARIOS = "usuarios.json"
RUTA_TRANSFERENCIAS = "transferencias.json"


# ------------------------------------------------------------------ Cliente
def elegir_destinatario(lista_usuarios: list, usuario: dict) -> int:
    """Pide el alias del destinatario hasta encontrarlo o hasta que el usuario decida salir.

    Devuelve el índice del destinatario en lista_usuarios, o -1 si se canceló.
    """
    indice_destino = -1
    continuar = True
    while continuar:
        alias = pedir_alias("Alias del destinatario: ")
        indice = buscar_indice_por_campo(lista_usuarios, "alias", alias)
        if alias == usuario["alias"]:
            mostrar_mensaje("No podés transferirte dinero a vos mismo.")
        elif indice == -1:
            mostrar_mensaje("No existe ningún usuario con ese alias.")
        else:
            indice_destino = indice
            continuar = False
        if continuar:
            continuar = pedir_confirmacion("¿Querés reintentar? (s/n): ")
    return indice_destino


def guardar_cambios_transferencia(lista_usuarios: list, lista_transferencias: list):
    """Persiste en los archivos JSON las listas de usuarios y de transferencias."""
    guardar_json(RUTA_USUARIOS, lista_usuarios)
    guardar_json(RUTA_TRANSFERENCIAS, lista_transferencias)


def confirmar_y_transferir(lista_usuarios: list, lista_transferencias: list, usuario: dict, indice_destino: int):
    """Pide el monto y la confirmación, y si el usuario confirma realiza y guarda la transferencia."""
    monto = pedir_monto(usuario["saldo"])
    destino = lista_usuarios[indice_destino]
    mostrar_mensaje(f"Vas a transferir $ {monto:.2f} a {destino['nombre']} {destino['apellido']}.")
    if pedir_confirmacion("¿Confirmás la transferencia? (s/n): "):
        aplicar_transferencia(lista_usuarios, lista_transferencias, usuario, indice_destino, monto)
        guardar_cambios_transferencia(lista_usuarios, lista_transferencias)
        mostrar_mensaje("Transferencia realizada con éxito.")
    else:
        mostrar_mensaje("Transferencia cancelada.")


def opcion_transferir(lista_usuarios: list, lista_transferencias: list, usuario: dict):
    """Opción 2 del cliente: transferir dinero a otro usuario por su alias."""
    if usuario["saldo"] <= 0:
        mostrar_mensaje("No tenés saldo disponible para transferir.")
    else:
        indice_destino = elegir_destinatario(lista_usuarios, usuario)
        if indice_destino == -1:
            mostrar_mensaje("Transferencia cancelada.")
        else:
            confirmar_y_transferir(lista_usuarios, lista_transferencias, usuario, indice_destino)


def opcion_historial(lista_transferencias: list, usuario: dict):
    """Opción 3 del cliente: muestra las transferencias en las que participó y sus estadísticas."""
    filtradas = filtrar_transferencias_usuario(lista_transferencias, usuario["cbu"])
    mostrar_historial(filtradas, usuario["cbu"])


def ejecutar_menu_cliente(lista_usuarios: list, lista_transferencias: list, usuario: dict):
    """Muestra el menú del cliente en bucle hasta que elige salir."""
    opcion = 0
    while opcion != 4:
        mostrar_menu_cliente(usuario)
        opcion = pedir_opcion(1, 4)
        if opcion == 1:
            mostrar_datos_personales(usuario)
        elif opcion == 2:
            opcion_transferir(lista_usuarios, lista_transferencias, usuario)
        elif opcion == 3:
            opcion_historial(lista_transferencias, usuario)
        else:
            mostrar_mensaje("¡Hasta luego!")


# ------------------------------------------------------------ Administrador
def pedir_datos_nuevo_cliente(lista_usuarios: list) -> dict:
    """Pide todos los datos de un cliente nuevo, genera su CBU y devuelve su diccionario."""
    nombre_usuario = pedir_nombre_usuario_nuevo(lista_usuarios)
    clave = pedir_clave()
    saldo = pedir_saldo()
    alias = pedir_alias_nuevo(lista_usuarios)
    nombre = pedir_nombre_persona("Nombre: ")
    apellido = pedir_nombre_persona("Apellido: ")
    dni = pedir_dni()
    fecha_nacimiento = pedir_fecha_nacimiento()
    cbu = generar_cbu(lista_usuarios)
    return crear_cliente(nombre_usuario, clave, saldo, cbu, alias, nombre, apellido, dni, fecha_nacimiento)


def opcion_agregar_usuario(lista_usuarios: list):
    """Opción 1 del administrador: da de alta un cliente nuevo si el administrador confirma."""
    nuevo = pedir_datos_nuevo_cliente(lista_usuarios)
    mostrar_datos_personales(nuevo)
    if pedir_confirmacion("¿Confirmás el alta del usuario? (s/n): "):
        lista_usuarios.append(nuevo)
        guardar_json(RUTA_USUARIOS, lista_usuarios)
        mostrar_mensaje("Usuario agregado correctamente.")
    else:
        mostrar_mensaje("Alta cancelada.")


def eliminar_cliente(lista_usuarios: list, indice: int):
    """Guarda un respaldo del usuario en su propio .json, lo quita de la lista y actualiza usuarios.json."""
    usuario = lista_usuarios[indice]
    guardar_json(armar_nombre_archivo_eliminado(usuario), usuario)
    lista_usuarios.pop(indice)
    guardar_json(RUTA_USUARIOS, lista_usuarios)


def opcion_eliminar_usuario(lista_usuarios: list):
    """Opción 2 del administrador: elimina un cliente luego de mostrar sus datos y pedir confirmación."""
    nombre_usuario = pedir_nombre_usuario("Nombre de usuario a eliminar: ")
    indice = buscar_indice_cliente(lista_usuarios, nombre_usuario)
    if indice == -1:
        mostrar_mensaje("No existe un cliente con ese nombre de usuario.")
    else:
        mostrar_datos_personales(lista_usuarios[indice])
        if pedir_confirmacion("¿Seguro que querés eliminarlo? (s/n): "):
            eliminar_cliente(lista_usuarios, indice)
            mostrar_mensaje("Usuario eliminado. Se guardó una copia en un archivo .json.")
        else:
            mostrar_mensaje("Eliminación cancelada.")


def opcion_mejores_transferencias(lista_transferencias: list):
    """Opción 3 del administrador: muestra el top 5 de transferencias por monto."""
    top = obtener_top_transferencias(lista_transferencias, 5)
    mostrar_top_transferencias(top)


def ejecutar_menu_administrador(lista_usuarios: list, lista_transferencias: list, usuario: dict):
    """Muestra el menú del administrador en bucle hasta que elige salir."""
    opcion = 0
    while opcion != 4:
        mostrar_menu_administrador(usuario)
        opcion = pedir_opcion(1, 4)
        if opcion == 1:
            opcion_agregar_usuario(lista_usuarios)
        elif opcion == 2:
            opcion_eliminar_usuario(lista_usuarios)
        elif opcion == 3:
            opcion_mejores_transferencias(lista_transferencias)
        else:
            mostrar_mensaje("¡Hasta luego!")
