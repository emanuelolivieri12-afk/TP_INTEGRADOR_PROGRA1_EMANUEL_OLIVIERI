from entradas import pedir_entero, cargar_matriz_manual
from archivos import leer_matriz_csv, guardar_matriz_csv
from funciones import (obtener_desaprobados, obtener_aplazos,
                       calcular_porcentaje_rango, mejores_trimestres)
from salidas import mostrar_alumnos, mostrar_porcentajes, mostrar_promedios


def ejecutar_menu():
    matriz = []
    carga_manual = False
    opcion = 0

    while opcion != 6:
        print("\n===== PARTE 1 - MATRICES Y CSV =====")
        print("1. Cargar notas")
        print("2. Mostrar alumnos desaprobados")
        print("3. Mostrar alumnos con aplazos")
        print("4. Mostrar porcentaje de aprobados y desaprobados")
        print("5. Mostrar trimestre con mejor promedio")
        print("6. Salir")
        opcion = pedir_entero("Seleccione una opcion: ")

        if opcion == 1:
            print("\n1. Carga secuencial")
            print("2. Carga desde notas.csv")
            tipo = pedir_entero("Seleccione el tipo de carga: ")
            while tipo != 1 and tipo != 2:
                print("Opcion invalida.")
                tipo = pedir_entero("Seleccione el tipo de carga: ")

            if tipo == 1:
                matriz = cargar_matriz_manual()
                carga_manual = True
                print("Notas cargadas correctamente.")
            else:
                matriz = leer_matriz_csv("notas.csv")
                if len(matriz) == 0:
                    print("No se pudo cargar el archivo: revise su estructura.")
                    carga_manual = False
                else:
                    carga_manual = False
                    print("Notas cargadas correctamente desde notas.csv.")

        elif opcion >= 2 and opcion <= 5:
            if len(matriz) == 0:
                print("Primero debe cargar las notas (opcion 1).")
            elif opcion == 2:
                mostrar_alumnos(matriz, obtener_desaprobados(matriz),
                                "ALUMNOS CON AL MENOS UNA NOTA MENOR A 7")
            elif opcion == 3:
                mostrar_alumnos(matriz, obtener_aplazos(matriz),
                                "ALUMNOS CON AL MENOS UNA NOTA MENOR A 4")
            elif opcion == 4:
                aprobados = calcular_porcentaje_rango(matriz, 7, 10)
                desaprobados = 100 - aprobados
                mostrar_porcentajes(aprobados, desaprobados)
            elif opcion == 5:
                mejores, promedios = mejores_trimestres(matriz)
                mostrar_promedios(mejores, promedios)

        elif opcion == 6:
            if len(matriz) != 0 and carga_manual:
                nombre = guardar_matriz_csv(matriz)
                print("La matriz se guardo en el archivo", nombre)
            print("Fin de la Parte 1.")
        else:
            print("Opcion inexistente.")
