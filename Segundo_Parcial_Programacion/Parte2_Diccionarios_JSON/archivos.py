import json


def cargar_alumnos_json(nombre_archivo):
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    alumnos = json.load(archivo)
    archivo.close()
    return alumnos
