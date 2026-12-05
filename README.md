# Fase 5 - Evaluación Final POA · Problema 1

**Curso:** Fundamentos de Programación (213022) - UNAD  
**Estudiante:** Antonny Jose Picalua Florez  
**Grupo:** 213022A_2204

## Descripción

Herramienta en Python que evalúa el nivel de compromiso de las sesiones de clientes de una plataforma digital.
Cada sesión se guarda en una matriz con el formato:

```
[ID del cliente, Duración de la sesión (segundos), Número de clics]
```

## Reglas de clasificación

| Nivel | Condición |
|-------|-----------|
| Alto  | Duración > 180 s **y** clics > 8 |
| Bajo  | Duración < 60 s **o** clics < 3 |
| Medio | Cualquier otro caso |

## Cómo ejecutarlo

Requiere Python 3.8 o superior. No usa librerías externas.

```bash
python problema1_compromiso_sesiones.py
```

Al iniciar, el programa muestra el informe de las 7 sesiones de ejemplo y luego un menú:

1. Ver informe de compromiso
2. Registrar una nueva sesión (valida el ID y que duración y clics sean enteros ≥ 0)
3. Ver resumen por nivel (cantidad y porcentaje)
4. Salir

## Estructura del código

| Función | Qué hace |
|---------|----------|
| `clasificar_compromiso(duracion, clics)` | Devuelve "Alto", "Medio" o "Bajo" según las reglas |
| `crear_matriz_inicial()` | Crea la matriz con las 7 sesiones iniciales |
| `mostrar_informe(sesiones)` | Recorre la matriz y muestra el ID y la clasificación de cada cliente |
| `contar_por_nivel(sesiones)` | Cuenta las sesiones de cada nivel |
| `mostrar_resumen(sesiones)` | Muestra cantidades y porcentajes por nivel |
| `leer_entero(mensaje)` | Pide un entero ≥ 0 hasta que el dato sea válido |
| `existe_id(sesiones, id_cliente)` | Indica si un ID ya está registrado |
| `registrar_sesion(sesiones)` | Agrega una sesión nueva y la clasifica |
| `mostrar_menu()` | Imprime las opciones |
| `main()` | Controla el menú con un ciclo `while` |

## Resultado con los datos iniciales

| ID | Duración (s) | Clics | Compromiso |
|----|-------------:|------:|------------|
| C001 | 240 | 12 | Alto |
| C002 | 45 | 5 | Bajo |
| C003 | 150 | 6 | Medio |
| C004 | 200 | 2 | Bajo |
| C005 | 180 | 10 | Medio |
| C006 | 95 | 9 | Medio |
| C007 | 320 | 15 | Alto |
