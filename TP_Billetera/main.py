from login import iniciar_sesion
from funciones import leer_json, buscar_indice_por_campo
from menu import ejecutar_menu_cliente, ejecutar_menu_administrador
from salidas import mostrar_bienvenida, mostrar_mensaje


def iniciar_programa(lista_usuarios: list, lista_transferencias: list):
    """Hace el login y abre el menú que corresponde al rol del usuario logueado."""
    usuario_login = iniciar_sesion(lista_usuarios, 6, 6)
    if usuario_login:
        # Se trabaja con el diccionario que vive dentro de lista_usuarios,
        # así los cambios de saldo quedan reflejados al guardar el JSON.
        indice = buscar_indice_por_campo(lista_usuarios, "nombre_usuario", usuario_login["nombre_usuario"])
        usuario = lista_usuarios[indice]
        if usuario["rol"] == "cliente":
            ejecutar_menu_cliente(lista_usuarios, lista_transferencias, usuario)
        else:
            ejecutar_menu_administrador(lista_usuarios, lista_transferencias, usuario)
    else:
        mostrar_mensaje("Se agotaron los intentos. El programa se cerrará por seguridad.")


def main():
    """Muestra la bienvenida, carga los archivos JSON y arranca el programa."""
    mostrar_bienvenida()
    lista_usuarios = leer_json("usuarios.json")
    lista_transferencias = leer_json("transferencias.json")
    if len(lista_usuarios) == 0:
        mostrar_mensaje("No se encontró usuarios.json o no tiene usuarios. No se puede iniciar sesión.")
    else:
        iniciar_programa(lista_usuarios, lista_transferencias)


if __name__ == "__main__":
    main()
