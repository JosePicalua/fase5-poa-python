# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Antonny Jose Picalua Florez
Grupo: 213022A_2204

Problema 1: Clasificación del nivel de compromiso de sesiones de clientes.

Cada fila de la matriz tiene el formato:
    [ID del cliente, Duración de la sesión (segundos), Número de clics]

Reglas de negocio:
    - "Alto"  si la duración es mayor a 180 s Y los clics son mayores a 8.
    - "Bajo"  si la duración es menor a 60 s O los clics son menores a 3.
    - "Medio" en cualquier otro caso.
"""

# ---------------------------------------------------------------------
# Constantes (umbrales de la lógica de negocio)
# ---------------------------------------------------------------------
DURACION_ALTA = 180   # segundos: por encima de este valor la sesión es larga
CLICS_ALTOS = 8       # clics: por encima de este valor hay mucha interacción
DURACION_BAJA = 60    # segundos: por debajo de este valor la sesión es corta
CLICS_BAJOS = 3       # clics: por debajo de este valor hay poca interacción

# Posiciones (columnas) de cada dato dentro de una fila de la matriz
COL_ID = 0
COL_DURACION = 1
COL_CLICS = 2

# Formato de cada línea del informe: N., ID, duración, clics y nivel
FORMATO_FILA = "{:<4}{:<12}{:>13}{:>8}   {}"


# ---------------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Devuelve "Alto", "Medio" o "Bajo" según la duración y los clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        nivel = "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        nivel = "Bajo"
    else:
        nivel = "Medio"
    return nivel


def crear_matriz_inicial():
    """Crea la matriz con las sesiones iniciales (mínimo 5)."""
    sesiones = [
        ["C001", 240, 12],
        ["C002", 45, 5],
        ["C003", 150, 6],
        ["C004", 200, 2],
        ["C005", 180, 10],
        ["C006", 95, 9],
        ["C007", 320, 15],
    ]
    return sesiones


def mostrar_informe(sesiones):
    """Recorre la matriz y muestra el ID del cliente y su clasificación."""
    print()
    print("=" * 56)
    print("     INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 56)
    print(FORMATO_FILA.format("N.", "ID cliente", "Duración (s)",
                              "Clics", "Compromiso"))
    print("-" * 56)
    for i in range(len(sesiones)):
        fila = sesiones[i]
        nivel = clasificar_compromiso(fila[COL_DURACION], fila[COL_CLICS])
        print(FORMATO_FILA.format(i + 1, fila[COL_ID], fila[COL_DURACION],
                                  fila[COL_CLICS], nivel))
    print("-" * 56)
    print(f"Total de sesiones evaluadas: {len(sesiones)}")


def contar_por_nivel(sesiones):
    """Cuenta cuántas sesiones hay de cada nivel de compromiso."""
    altos = 0
    medios = 0
    bajos = 0
    for fila in sesiones:
        nivel = clasificar_compromiso(fila[COL_DURACION], fila[COL_CLICS])
        if nivel == "Alto":
            altos = altos + 1
        elif nivel == "Medio":
            medios = medios + 1
        else:
            bajos = bajos + 1
    return altos, medios, bajos


def mostrar_resumen(sesiones):
    """Muestra la cantidad y el porcentaje de sesiones por nivel."""
    altos, medios, bajos = contar_por_nivel(sesiones)
    total = len(sesiones)
    print()
    print("RESUMEN POR NIVEL DE COMPROMISO")
    print("-" * 40)
    print(f"{'Nivel':<10}{'Sesiones':>10}{'Porcentaje':>14}")
    print(f"{'Alto':<10}{altos:>10}{altos * 100 / total:>13.1f}%")
    print(f"{'Medio':<10}{medios:>10}{medios * 100 / total:>13.1f}%")
    print(f"{'Bajo':<10}{bajos:>10}{bajos * 100 / total:>13.1f}%")
    print("-" * 40)
    print(f"{'Total':<10}{total:>10}")


def leer_entero(mensaje):
    """Pide un número entero mayor o igual a cero hasta que sea válido."""
    texto = input(mensaje).strip()
    while not texto.isdigit():
        print("  Valor no válido. Escriba un número entero mayor o igual a 0.")
        texto = input(mensaje).strip()
    return int(texto)


def existe_id(sesiones, id_cliente):
    """Indica si un ID de cliente ya está registrado en la matriz."""
    encontrado = False
    for fila in sesiones:
        if fila[COL_ID] == id_cliente:
            encontrado = True
    return encontrado


def registrar_sesion(sesiones):
    """Pide los datos de una nueva sesión, la clasifica y la agrega."""
    print()
    print("REGISTRAR NUEVA SESIÓN")
    id_cliente = input("ID del cliente: ").strip().upper()
    while id_cliente == "" or existe_id(sesiones, id_cliente):
        if id_cliente == "":
            print("  El ID no puede estar vacío.")
        else:
            print("  Ese ID ya existe. Escriba otro.")
        id_cliente = input("ID del cliente: ").strip().upper()
    duracion = leer_entero("Duración de la sesión (segundos): ")
    clics = leer_entero("Número de clics: ")
    sesiones.append([id_cliente, duracion, clics])
    nivel = clasificar_compromiso(duracion, clics)
    print(f"  Sesión registrada. Compromiso de {id_cliente}: {nivel}")


def mostrar_menu():
    """Muestra las opciones del programa."""
    print()
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Ver informe de compromiso")
    print("2. Registrar una nueva sesión")
    print("3. Ver resumen por nivel")
    print("4. Salir")


# ---------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------
def main():
    sesiones = crear_matriz_inicial()
    print("Herramienta de evaluación del compromiso de sesiones")
    mostrar_informe(sesiones)

    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Elija una opción (1-4): ").strip()
        if opcion == "1":
            mostrar_informe(sesiones)
        elif opcion == "2":
            registrar_sesion(sesiones)
        elif opcion == "3":
            mostrar_resumen(sesiones)
        elif opcion == "4":
            print("Programa finalizado. ¡Hasta pronto!")
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
