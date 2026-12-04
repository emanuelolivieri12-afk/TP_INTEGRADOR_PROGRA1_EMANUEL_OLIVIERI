from entradas import pedir_entero
from archivos import cargar_alumnos_json
from funciones import (filtrar_por_plan, filtrar_egresados_antes_de_2000,
                       filtrar_salon_fama, calcular_promedio_general,
                       ordenar_por_apellido)
from salidas import mostrar_alumnos, mostrar_promedio_general


def ejecutar_menu():
    alumnos = []
    opcion = 0

    while opcion != 6:
        print("\n===== PARTE 2 - DICCIONARIOS Y JSON =====")
        print("1. Cargar alumnos")
        print("2. Mostrar egresados por plan")
        print("3. Mostrar egresados anteriores al 2000")
        print("4. Salon de la fama")
        print("5. Mostrar alumnos por apellido")
        print("6. Salir")
        opcion = pedir_entero("Seleccione una opcion: ")

        if opcion == 1:
            alumnos = cargar_alumnos_json("alumnos.json")
            print("Se cargaron", len(alumnos), "alumnos correctamente.")

        elif opcion >= 2 and opcion <= 5:
            if len(alumnos) == 0:
                print("Primero debe cargar los alumnos (opcion 1).")
            elif opcion == 2:
                print("Planes disponibles: 1991, 2003 y 2024")
                plan = pedir_entero("Ingrese el plan: ")
                while plan != 1991 and plan != 2003 and plan != 2024:
                    print("Plan invalido.")
                    plan = pedir_entero("Ingrese el plan: ")
                encontrados = filtrar_por_plan(alumnos, plan)
                mostrar_alumnos(encontrados, "EGRESADOS DEL PLAN " + str(plan))
            elif opcion == 3:
                encontrados = filtrar_egresados_antes_de_2000(alumnos)
                mostrar_alumnos(encontrados, "EGRESADOS ANTERIORES AL 2000")
                if len(encontrados) > 0:
                    print("Nota promedio general:", round(
                        calcular_promedio_general(encontrados), 2))
            elif opcion == 4:
                encontrados = filtrar_salon_fama(alumnos)
                mostrar_alumnos(encontrados, "SALON DE LA FAMA (PROMEDIO MAYOR A 9)")
                if len(encontrados) > 0:
                    print("Nota promedio general:", round(
                        calcular_promedio_general(encontrados), 2))
            elif opcion == 5:
                ordenados = ordenar_por_apellido(alumnos)
                mostrar_alumnos(ordenados, "ALUMNOS ORDENADOS POR APELLIDO (A-Z)")

        elif opcion == 6:
            print("Fin de la Parte 2.")
        else:
            print("Opcion inexistente.")
