# Gestión de Datos de Países en Python

Trabajo Práctico Integrador (TPI) — Programación 1
Tecnicatura Universitaria en Programación a Distancia — UTN

## Descripción del programa

Esta aplicación de consola permite gestionar información sobre países (nombre,
población, superficie y continente) a partir de un archivo CSV. El sistema
ofrece un menú interactivo que permite agregar países, actualizar sus datos,
buscar, filtrar, ordenar y obtener estadísticas sobre el conjunto de datos.

El programa fue desarrollado aplicando los conceptos vistos en la materia:
listas, diccionarios, funciones, estructuras condicionales y repetitivas,
algoritmos de ordenamiento, cálculo de estadísticas básicas y manejo de
archivos CSV. El ordenamiento y la búsqueda de mayor/menor población están
implementados con bucles propios.
## Estructura de datos

Cada país se representa como un diccionario de Python:

```python
{
    'nombre': 'Argentina',
    'poblacion': 45892906,
    'superficie': 2780400,
    'continente': 'América'
}
```

El conjunto completo de países se almacena en una **lista de diccionarios**,
que es la estructura principal con la que trabaja todo el programa.

## Requisitos

- Python 3.8 o superior (no se utilizan librerías externas, solo el módulo
  estándar `csv`).

## Archivos del proyecto

| Archivo      | Descripción                                              |
|--------------|-----------------------------------------------------------|
| `TPI_Perafan_Agustin.py`      | Código fuente completo de la aplicación.                  |
| `paises.csv` | Dataset base con 30 países de todos los continentes.      |
| `Informe_TPI_Paises.docx` | Informe académico y técnico del trabajo.      |
| `README.md`  | Este archivo.                                              |

## Cómo ejecutar el programa

1. Cloná o descargá este repositorio.
2. Asegurate de tener `v3.py` y `paises.csv` en la misma carpeta.
3. Abrí la línea `ARCHIVO_CSV` en `v3.py` y confirmá que diga:
   ```python
   ARCHIVO_CSV = 'paises.csv'
   ```
4. Abrí una terminal en esa carpeta y ejecutá:

```bash
python3 v3.py
```

## Menú de opciones

Al ejecutar el programa se muestra el siguiente menú:

```
GESTIÓN DE DATOS DE PAÍSES
1) Agregar país
2) Actualizar población/superficie de un país
3) Buscar país por nombre
4) Filtrar países
5) Ordenar países
6) Mostrar estadísticas
0) Salir
```

### 1) Agregar país
Solicita nombre, población, superficie y continente. No permite campos
vacíos ni nombres duplicados.

### 2) Actualizar país
Busca un país por nombre exacto y permite modificar su población y
superficie.

### 3) Buscar país
Permite elegir entre coincidencia exacta o parcial del nombre.

### 4) Filtrar países
Permite filtrar por continente, por rango de población o por rango de
superficie (los límites de rango pueden dejarse vacíos si no se quiere
acotar ese extremo).

### 5) Ordenar países
Permite ordenar por nombre, población o superficie, en orden ascendente
o descendente.

### 6) Mostrar estadísticas
Muestra país con mayor y menor población, promedio de población, promedio
de superficie y cantidad de países por continente.

### 0) Salir
Cierra el programa.

## Ejemplos de entrada/salida

**Ejemplo: agregar un país**

```
Seleccione una opción: 1

--- Agregar nuevo país ---
Nombre del país: Portugal
Población: 10300000
Superficie (km2): 92090
Continente: Europa

País "Portugal" agregado correctamente.
```

**Ejemplo: filtrar por continente**

```
Seleccione una opción: 4

--- Filtrar países ---
1) Por continente
2) Por rango de población
3) Por rango de superficie
Seleccione una opción: 1
Continente a filtrar: Asia

--- Países del continente "Asia" ---
  China | Población: 1,412,175,000 | Superficie: 9,562,910 km2 | Continente: Asia
  India | Población: 1,417,173,173 | Superficie: 3,287,259 km2 | Continente: Asia
  Japón | Población: 125,124,989 | Superficie: 377,970 km2 | Continente: Asia
  ...

Total: 7 país/es.
```

**Ejemplo: mostrar estadísticas**

```
Seleccione una opción: 6

--- Estadísticas ---
País con mayor población: India (1,417,173,173 habitantes)
País con menor población: Nueva Zelanda (5,124,100 habitantes)
Promedio de población: 185,346,432.83 habitantes
Promedio de superficie: 2,903,372.80 km2

Cantidad de países por continente:
  - América: 8
  - Asia: 7
  - Europa: 7
  - Oceanía: 2
  - África: 6
```

## Fuente de los datos

El archivo `paises.csv` contiene datos reales de población y superficie
tomados del Banco Mundial (World Bank Open Data):
- Población: indicador "Population, total" (datos 2022).
- Superficie: indicador "Surface area (sq. km)".

## Documentación y video

- Documentación: `Informe_TPI_Paises.docx` (incluido en este repositorio).
- Video demostrativo: https://youtu.be/lQvAiGGpTSU

## Integrante

- Perafán, Agustín

## Materia

Programación 1 — Tecnicatura Universitaria en Programación a Distancia — UTN
