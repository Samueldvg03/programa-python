# Fase 5 – Evaluación Final POA: Problema 5

Solución en Python del **Problema 5: horas trabajadas por un equipo durante la semana**, del curso Fundamentos de Programación (213022) de la UNAD.

- **Estudiante:** Samuel David Vallejo González
- **Grupo:** 213022A_2204
- **Programa:** Ingeniería de Sistemas

## Descripción del problema

Una matriz registra las horas trabajadas por un equipo de 4 personas con el formato:

```
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

El programa calcula el total de horas semanales de cada persona y clasifica su jornada:

- **Sobretiempo:** el total es mayor a 40 horas.
- **Horario estándar:** el total es menor o igual a 40 horas.

## Cómo ejecutarlo

Requiere Python 3. No usa librerías externas.

```bash
python fase5_problema5_horas.py
```

## Resultado esperado

```
==============================================================================
INFORME SEMANAL DE HORAS TRABAJADAS
Umbral de jornada estándar: 40 horas
==============================================================================
Recurso            Lun   Mar   Mié   Jue   Vie   Total   Clasificación
------------------------------------------------------------------------------
Ana Torres         8.0   8.0   9.0   8.0   8.0    41.0   Sobretiempo
Carlos Ruiz        8.0   8.0   8.0   8.0   8.0    40.0   Horario estándar
Laura Gómez        9.5  10.0   9.0   8.5   9.0    46.0   Sobretiempo
Diego Martínez     6.0   7.0   8.0   6.5   7.0    34.5   Horario estándar
------------------------------------------------------------------------------
Total de horas del equipo: 161.5
Promedio de horas por recurso: 40.4
Recursos en sobretiempo: 2 de 4
```

## Estructura de la solución

| Función | Qué hace |
|---|---|
| `es_hora_valida(valor)` | Verifica que las horas de un día sean un número entre 0 y 24. |
| `calcular_total_horas(fila)` | Suma las horas de lunes a viernes con un ciclo `for`. |
| `clasificar_jornada(total_horas)` | Retorna "Sobretiempo" si el total supera 40 horas o "Horario estándar" si no. |
| `evaluar_recurso(fila)` | Calcula el total y la clasificación de un recurso; es la función que pide el enunciado. |
| `mostrar_informe(matriz)` | Recorre la matriz, imprime el informe y el resumen del equipo. |
