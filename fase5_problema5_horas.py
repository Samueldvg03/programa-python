"""
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana.

Curso: Fundamentos de Programación (213022) - UNAD
Autor: Samuel David Vallejo González - Grupo 213022A_2204

El programa guarda en una matriz las horas que trabajó cada recurso de
lunes a viernes, calcula el total semanal de cada persona y clasifica su
jornada: "Sobretiempo" si supera las 40 horas u "Horario estándar" si no
las supera. Al final muestra un informe con el detalle y un resumen.
"""

# ---------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------
UMBRAL_HORAS_SEMANALES = 40
HORAS_MAXIMAS_DIA = 24
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# ---------------------------------------------------------------------
# Matriz de datos
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------
HORAS_EQUIPO = [
    ["Ana Torres", 8, 8, 9, 8, 8],
    ["Carlos Ruiz", 8, 8, 8, 8, 8],
    ["Laura Gómez", 9.5, 10, 9, 8.5, 9],
    ["Diego Martínez", 6, 7, 8, 6.5, 7],
]


def es_hora_valida(valor):
    """
    Verifica que las horas de un día sean un dato válido.

    Parámetros:
        valor: horas registradas para un día.

    Retorna:
        bool: True si el valor es un número (int o float) entre 0 y 24;
        False en cualquier otro caso.
    """
    if isinstance(valor, bool):
        return False
    if not isinstance(valor, (int, float)):
        return False
    return 0 <= valor <= HORAS_MAXIMAS_DIA


def calcular_total_horas(fila):
    """
    Suma las horas trabajadas de lunes a viernes de un recurso.

    Parámetros:
        fila (list): fila de la matriz con el nombre y las horas de los
        cinco días.

    Retorna:
        float o int: total de horas de la semana, o None si alguno de los
        días tiene un dato no válido.
    """
    total = 0
    for columna in range(1, len(DIAS_SEMANA) + 1):
        horas_dia = fila[columna]
        if not es_hora_valida(horas_dia):
            return None
        total = total + horas_dia
    return total


def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral según el total de horas semanales.

    Parámetros:
        total_horas (float o int): horas trabajadas en la semana.

    Retorna:
        str: "Sobretiempo" si el total es mayor a 40 horas;
        "Horario estándar" si es menor o igual a 40.
    """
    if total_horas > UMBRAL_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return clasificacion


def evaluar_recurso(fila):
    """
    Calcula el total de horas semanales de un recurso y clasifica su
    jornada laboral.

    Parámetros:
        fila (list): fila de la matriz con el formato
        [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes].

    Retorna:
        tuple: (total_horas, clasificacion). Si la fila está incompleta o
        tiene datos no válidos, retorna (None, "Datos inválidos").
    """
    if len(fila) != len(DIAS_SEMANA) + 1:
        return None, "Datos inválidos"

    total_horas = calcular_total_horas(fila)
    if total_horas is None:
        return None, "Datos inválidos"

    return total_horas, clasificar_jornada(total_horas)


def mostrar_informe(matriz):
    """
    Muestra el informe de horas trabajadas y un resumen del equipo.

    Por cada recurso imprime las horas de cada día, el total semanal y la
    clasificación de la jornada. Al final imprime el total de horas del
    equipo, el promedio por recurso y cuántos recursos están en
    sobretiempo.

    Parámetros:
        matriz (list): matriz de horas del equipo.
    """
    encabezado_dias = ""
    for dia in DIAS_SEMANA:
        encabezado_dias = encabezado_dias + f"{dia[:3]:>6}"

    print("=" * 78)
    print("INFORME SEMANAL DE HORAS TRABAJADAS")
    print(f"Umbral de jornada estándar: {UMBRAL_HORAS_SEMANALES} horas")
    print("=" * 78)
    print(f"{'Recurso':<16}{encabezado_dias}{'Total':>8}   Clasificación")
    print("-" * 78)

    total_equipo = 0
    recursos_validos = 0
    recursos_sobretiempo = 0

    for fila in matriz:
        nombre = fila[0]
        total_horas, clasificacion = evaluar_recurso(fila)

        if total_horas is None:
            print(f"{nombre:<16}{'Revisar los datos de esta fila':<38}"
                  f"   {clasificacion}")
            continue

        detalle_dias = ""
        for columna in range(1, len(DIAS_SEMANA) + 1):
            detalle_dias = detalle_dias + f"{fila[columna]:>6.1f}"

        print(f"{nombre:<16}{detalle_dias}{total_horas:>8.1f}"
              f"   {clasificacion}")

        total_equipo = total_equipo + total_horas
        recursos_validos = recursos_validos + 1
        if clasificacion == "Sobretiempo":
            recursos_sobretiempo = recursos_sobretiempo + 1

    print("-" * 78)
    if recursos_validos > 0:
        promedio = total_equipo / recursos_validos
        print(f"Total de horas del equipo: {total_equipo:.1f}")
        print(f"Promedio de horas por recurso: {promedio:.1f}")
        print(f"Recursos en sobretiempo: {recursos_sobretiempo} "
              f"de {recursos_validos}")
    else:
        print("No hay registros válidos para resumir.")


if __name__ == "__main__":
    mostrar_informe(HORAS_EQUIPO)
