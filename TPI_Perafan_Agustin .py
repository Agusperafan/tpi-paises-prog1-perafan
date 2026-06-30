# Trabajo Practico Integrador - Programacion 1
import csv

ARCHIVO_CSV = 'paises.csv'
ENCABEZADOS = ['nombre', 'poblacion', 'superficie', 'continente']

def cargar_paises(ruta_archivo):
    #Lee el archivo CSV y devuelve una lista de diccionarios de paises
    paises = []
    try:
        with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames is None or set(ENCABEZADOS) - set(lector.fieldnames):
                print('\n ERROR! El archivo CSV no tiene el formato esperado.')
                print(f'Se esperaban las columnas: {ENCABEZADOS}') 
                print('Se iniciará el sistema con una lista de países vacía.\n')
                return []
            numero_fila = 1
            for fila in lector:
                numero_fila += 1
                pais = convertir_fila_a_pais(fila, numero_fila)
                if pais is not None:
                    paises.append(pais)
    except FileNotFoundError:
        print(f'\n No se encontró el archivo "{ruta_archivo}".')
        print('Se iniciará el sistema con una lista de países vacía.\n')
        return []
    except OSError as error:
        print(f'\nERROR! No se pudo leer el archivo "{ruta_archivo}": {error}')
        return []
    print(f'\n Se cargaron {len(paises)} país/es desde "{ruta_archivo}".\n')
    return paises

def convertir_fila_a_pais(fila, numero_fila):
    #Convierte una fila del CSV en un diccionario de pais, validando tipos y campos vacios
    try:
        nombre = fila['nombre'].strip()
        continente = fila['continente'].strip()
        poblacion_texto = fila['poblacion'].strip()
        superficie_texto = fila['superficie'].strip()
        if not nombre or not continente or not poblacion_texto or not superficie_texto:
            print(f' Fila {numero_fila}: contiene campos vacíos. Se descarta.')
            return None
        poblacion = int(poblacion_texto)
        superficie = int(superficie_texto)
        if poblacion < 0 or superficie < 0:
            print(f' Fila {numero_fila}: población o superficie negativa. Se descarta.')
            return None
        return {
            'nombre': nombre,
            'poblacion': poblacion,
            'superficie': superficie,
            'continente': continente,
        }
    except (ValueError, KeyError) as error:
        print(f' Fila {numero_fila}: error de formato ({error}). Se descarta.')
        return None

def pedir_opcion_menu(mensaje, opciones_validas):
    # Solicita una opcion de menu valida
    while True:
        opcion = input(mensaje).strip()
        if opcion in opciones_validas:
            return opcion
        print('ERROR! Opción inválida. Intente nuevamente.')

def agregar_pais(paises):
    #Solicita datos de un pais nuevo y lo agrega, validando duplicados y vacios
    print('\n--- Agregar nuevo país ---')
    while True:
        nombre = pedir_texto_no_vacio('Nombre del país: ')
        if existe_pais(paises, nombre):
            print(f'ERROR! Ya existe un país llamado "{nombre}". Ingrese otro nombre.')
            continue
        break
    poblacion = pedir_entero_no_negativo('Población: ')
    superficie = pedir_entero_no_negativo('Superficie (km2): ')
    continente = pedir_texto_no_vacio('Continente: ')
    nuevo_pais = {
        'nombre': nombre,
        'poblacion': poblacion,
        'superficie': superficie,
        'continente': continente,
    }
    paises.append(nuevo_pais)
    print(f'\n País "{nombre}" agregado correctamente.')

def pedir_texto_no_vacio(mensaje):
    # Solicita un texto por teclado, validando que no quede vacio
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print('ERROR! El campo no puede estar vacío. Intente nuevamente.')

def existe_pais(paises, nombre):
    #Verifica si ya existe un pais con ese nombre
    nombre_normalizado = nombre.strip().lower()
    for pais in paises:
        if pais['nombre'].lower() == nombre_normalizado:
            return True
    return False

def actualizar_pais(paises):
    #Actualiza poblacion y superficie de un pais existente
    print('\n--- Actualizar país ---')
    nombre = pedir_texto_no_vacio('Nombre exacto del país a actualizar: ')
    pais = buscar_pais_por_nombre_exacto(paises, nombre)
    if pais is None:
        print(f'ERROR No se encontró ningún país llamado "{nombre}".')
        return
    print(f'País encontrado: {pais["nombre"]} (Población: {pais["poblacion"]}, Superficie: {pais["superficie"]} km2)')
    nueva_poblacion = pedir_entero_no_negativo('Nueva población: ')
    nueva_superficie = pedir_entero_no_negativo('Nueva superficie (km2): ')
    pais['poblacion'] = nueva_poblacion
    pais['superficie'] = nueva_superficie
    print(f'\n Datos de "{pais["nombre"]}" actualizados correctamente.')

def pedir_entero_no_negativo(mensaje):
    #Solicita un numero entero no negativo
    while True:
        texto = input(mensaje).strip()
        try:
            numero = int(texto)
            if numero < 0:
                print('ERROR! El valor no puede ser negativo. Intente nuevamente.')
                continue
            return numero
        except ValueError:
            print('ERROR! Debe ingresar un número entero válido. Intente nuevamente.')

def menu_buscar(paises):
    #Submenu para buscar un pais por nombre, exacto o parcial
    print('\n--- Buscar país ---')
    print('1) Coincidencia exacta')
    print('2) Coincidencia parcial')
    opcion = pedir_opcion_menu('Seleccione una opción: ', {'1', '2'})
    nombre = pedir_texto_no_vacio('Ingrese el nombre a buscar: ')
    if opcion == '1':
        pais = buscar_pais_por_nombre_exacto(paises, nombre)
        resultados = [pais] if pais else []
        mostrar_listado_paises(resultados, 'Resultado de búsqueda exacta')
    else:
        resultados = buscar_paises_por_coincidencia(paises, nombre)
        mostrar_listado_paises(resultados, 'Resultado de búsqueda parcial')

def buscar_pais_por_nombre_exacto(paises, nombre):
    #Busca un pais por coincidencia exacta de nombre.
    nombre_normalizado = nombre.strip().lower()
    for pais in paises:
        if pais['nombre'].lower() == nombre_normalizado:
            return pais
    return None

def buscar_paises_por_coincidencia(paises, texto_busqueda):
    # Busca paises cuyo nombre contenga el texto indicado
    texto_normalizado = texto_busqueda.strip().lower()
    resultados = []
    for pais in paises:
        if texto_normalizado in pais['nombre'].lower():
            resultados.append(pais)
    return resultados

def menu_filtrar(paises):
    #Submenu para filtrar paises por continente, poblacion o superficie
    print('\n--- Filtrar países ---')
    print('1) Por continente')
    print('2) Por rango de población')
    print('3) Por rango de superficie')
    opcion = pedir_opcion_menu('Seleccione una opción: ', {'1', '2', '3'})
    if opcion == '1':
        continente = pedir_texto_no_vacio('Continente a filtrar: ')
        resultados = filtrar_por_continente(paises, continente)
        mostrar_listado_paises(resultados, f'Países del continente "{continente}"')
    elif opcion == '2':
        print('Deje vacío y presione Enter si no desea límite inferior/superior.')
        minimo = pedir_entero_opcional('Población mínima: ')
        maximo = pedir_entero_opcional('Población máxima: ')
        resultados = filtrar_por_rango(paises,'poblacion', minimo, maximo)
        mostrar_listado_paises(resultados, 'Países filtrados por población')
    else:
        print('Deje vacío y presione Enter si no desea límite inferior/superior.')
        minimo = pedir_entero_opcional('Superficie mínima (km2): ')
        maximo = pedir_entero_opcional('Superficie máxima (km2): ')
        resultados = filtrar_por_rango(paises,'superficie', minimo, maximo)
        mostrar_listado_paises(resultados, 'Países filtrados por superficie')

def filtrar_por_continente(paises, continente):
    # Filtra los paises que pertenecen a un continente determinado
    continente_normalizado = continente.strip().lower()
    return [p for p in paises if p['continente'].lower() == continente_normalizado]

def mostrar_listado_paises(paises, titulo='Listado de paises'):
    # Muestra una lista de paises con un titulo descriptivo
    print(f'\n--- {titulo} ---')
    if not paises:
        print('No se encontraron países que coincidan con el criterio indicado.')
        return
    for pais in paises:
        mostrar_pais(pais)
    print(f'\nTotal: {len(paises)} país/es.')

def pedir_entero_opcional(mensaje):
#Solicita un entero permitiendo dejarlo vacio
    while True:
        texto = input(mensaje).strip()
        if texto == '':
            return None
        try:
            numero = int(texto)
            if numero < 0:
                print('ERROR! El valor no puede ser negativo. Intente nuevamente.')
                continue
            return numero
        except ValueError:
            print('ERROR! Debe ingresar un número entero válido o dejar vacío.')

def filtrar_por_rango(paises, clave, valor_min, valor_max):
    resultado = []
    for pais in paises:
        cumple_minimo = valor_min is None or pais[clave] >= valor_min
        cumple_maximo = valor_max is None or pais[clave] <= valor_max
        if cumple_minimo and cumple_maximo:
            resultado.append(pais)
    return resultado

def menu_ordenar(paises):
    # Submenu para ordenar paises por nombre, poblacion o superficie
    print('\n--- Ordenar países ---')
    print('1) Por nombre')
    print('2) Por población')
    print('3) Por superficie')
    opcion = pedir_opcion_menu('Seleccione una opción: ', {'1', '2', '3'})
    claves = {'1': 'nombre', '2': 'poblacion', '3': 'superficie'}
    clave = claves[opcion]
    print('1) Ascendente')
    print('2) Descendente')
    orden = pedir_opcion_menu('Seleccione una opción: ', {'1', '2'})
    descendente = (orden == '2')
    resultado = ordenar_paises(paises, clave, descendente)
    direccion = 'descendente' if descendente else 'ascendente'
    mostrar_listado_paises(resultado, f'Países ordenados por {clave} ({direccion})')

def ordenar_paises(paises, clave, descendente=False):
    #Devuelve una nueva lista de paises ordenada, usando ordenamiento por inserccion
    copia = list(paises)
    cantidad = len(copia)
    for i in range(1, cantidad):
        actual = copia[i]
        j = i - 1
        while j >= 0 and _debe_ir_antes(actual, copia[j], clave, descendente):
            copia[j + 1] = copia[j]
            j = j - 1
        copia[j + 1] = actual
    return copia

def _debe_ir_antes(pais_a, pais_b, clave, descendente):
    #Compara dos paises segun la clave indicada y devuelve True si pais_a debe ir antes que pais_b
    if clave == 'nombre':
        valor_a = pais_a['nombre'].lower()
        valor_b = pais_b['nombre'].lower()
    elif clave == 'poblacion':
        valor_a = pais_a['poblacion']
        valor_b = pais_b['poblacion']
    else:
        valor_a = pais_a['superficie']
        valor_b = pais_b['superficie']
    if descendente:
        return valor_a > valor_b
    else:
        return valor_a < valor_b

def mostrar_estadisticas(paises):
    # Muestra mayor/menor poblacion, promedios y cantidad de paises por continente
    print('\n--- Estadísticas ---')
    if not paises:
        print(' No hay países cargados para calcular estadísticas.')
        return
    mayor = pais_extremo_poblacion(paises, 'mayor')
    menor = pais_extremo_poblacion(paises, 'menor')
    print(f'País con mayor población: {mayor["nombre"]} ({mayor["poblacion"]:,} habitantes)')
    print(f'País con menor población: {menor["nombre"]} ({menor["poblacion"]:,} habitantes)')
    print(f'Promedio de población: {promedio(paises, "poblacion"):,.2f} habitantes')
    print(f'Promedio de superficie: {promedio(paises, "superficie"):,.2f} km2')
    print('\nCantidad de países por continente:')
    conteo = cantidad_paises_por_continente(paises)
    for continente, cantidad in sorted(conteo.items()):
        print(f'  - {continente}: {cantidad}')

def pais_extremo_poblacion(paises, tipo):
    #Devuelve el pais con mayor o menor poblacion segun el tipo indicado, o None si la lista esta vacia
    if not paises:
        return None
    resultado = paises[0]
    for pais in paises:
        if tipo == 'menor' and pais['poblacion'] < resultado['poblacion']:
            resultado = pais
        elif tipo == 'mayor' and pais['poblacion'] > resultado['poblacion']:
            resultado = pais
    return resultado

def promedio(paises, clave):
    #Calcula el promedio de un campo numerico (poblacion o superficie) de todos los paises
    if not paises:
        return 0
    total = sum(p[clave] for p in paises)
    return total / len(paises)

def cantidad_paises_por_continente(paises):
    #Cuenta cuantos paises hay registrados por cada continente
    conteo = {}
    for pais in paises:
        continente = pais['continente']
        conteo[continente] = conteo.get(continente, 0) + 1
    return conteo

def mostrar_pais(pais):
    # Muestra los datos de un unico pais
    print(f'  {pais["nombre"]} | Población: {pais["poblacion"]:,} | Superficie: {pais["superficie"]:,} km2 | Continente: {pais["continente"]}')

def mostrar_menu_principal():
    #Imprime las opciones del menu principal
    print('\nGESTIÓN DE DATOS DE PAÍSES')
    print('1) Agregar país')
    print('2) Actualizar población/superficie de un país')
    print('3) Buscar país por nombre')
    print('4) Filtrar países')
    print('5) Ordenar países')
    print('6) Mostrar estadísticas')
    print('0) Salir')
    print()


paises = cargar_paises(ARCHIVO_CSV)
opciones_validas = {'0', '1', '2', '3', '4', '5', '6'}
while True:
    mostrar_menu_principal()
    opcion = pedir_opcion_menu('Seleccione una opción: ', opciones_validas)
    if opcion == '1':
        agregar_pais(paises)
    elif opcion == '2':
        actualizar_pais(paises)
    elif opcion == '3':
        menu_buscar(paises)
    elif opcion == '4':
        menu_filtrar(paises)
    elif opcion == '5':
        menu_ordenar(paises)
    elif opcion == '6':
        mostrar_estadisticas(paises)
    elif opcion == '0':
        print('\n¡Hasta luego!')
        break