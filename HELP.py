import csv
import os

# ============================================================
# CONFIGURACIÓN GLOBAL
# Aquí definimos el nombre del archivo y los campos del CSV.
# Todos los campos que tiene un estudiante.
# ============================================================
ARCHIVO = "estudiantes.csv"
CAMPOS  = ["id", "nombre", "apellido", "edad", "nivel_ingles"]


# ============================================================
# FUNCIÓN: INICIALIZAR ARCHIVO
# Si el archivo CSV no existe, lo crea con los encabezados.
# Esto se llama automáticamente antes de cualquier operación.
# ============================================================
def inicializar_archivo():
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()


# ============================================================
# FUNCIÓN: LEER REGISTROS  →  READ (el R del CRUD)
# Abre el CSV y devuelve todos los estudiantes como una lista
# de diccionarios. Si no hay registros, devuelve lista vacía.
# ============================================================
def leer_registros():
    inicializar_archivo()
    with open(ARCHIVO, mode="r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ============================================================
# FUNCIÓN: GENERAR ID
# Busca el ID más alto ya registrado y le suma 1.
# Así cada estudiante nuevo recibe un ID único automáticamente.
# ============================================================
def generar_id():
    registros = leer_registros()
    # Si no hay nadie, el primer ID será 1
    if not registros:
        return 1
    ids_existentes = [int(r["id"]) for r in registros]
    return max(ids_existentes) + 1


# ============================================================
# FUNCIÓN: CREAR ESTUDIANTE  →  CREATE (el C del CRUD)
# Pide los datos por teclado y agrega una fila nueva al CSV.
# ============================================================
def crear_estudiante():
    print("\n--- CREAR ESTUDIANTE ---")

    # Pedimos cada dato al usuario
    nombre       = input("Nombre        : ").strip()
    apellido     = input("Apellido      : ").strip()
    edad         = input("Edad          : ").strip()
    nivel_ingles = input("Nivel inglés  : ").strip()

    # Armamos el diccionario del nuevo estudiante
    nuevo = {
        "id"           : generar_id(),
        "nombre"       : nombre,
        "apellido"     : apellido,
        "edad"         : edad,
        "nivel_ingles" : nivel_ingles
    }

    # Abrimos el archivo en modo "append" (a) para NO borrar lo anterior
    with open(ARCHIVO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writerow(nuevo)

    print(f"\n✓ Estudiante '{nombre} {apellido}' creado con ID {nuevo['id']}.")


# ============================================================
# FUNCIÓN: LISTAR ESTUDIANTES  →  READ (el R del CRUD)
# Muestra todos los estudiantes guardados en el CSV.
# Usa la misma lógica de la guía de la matriz para recorrer.
# ============================================================
def listar_estudiantes():
    print("\n--- LISTA DE ESTUDIANTES ---")
    registros = leer_registros()

    # Si no hay nadie, avisamos y salimos
    if not registros:
        print("No hay estudiantes registrados.")
        return

    # RECORREMOS la lista, igual que se recorre una matriz con for
    for fila in registros:
        print(
            f"  ID: {fila['id']} | "
            f"{fila['nombre']} {fila['apellido']} | "
            f"Edad: {fila['edad']} | "
            f"Inglés: {fila['nivel_ingles']}"
        )


# ============================================================
# FUNCIÓN: BUSCAR POR ID
# Recorre todos los registros buscando el ID indicado.
# Si lo encuentra devuelve el diccionario, si no devuelve None.
# (Basado en la técnica de búsqueda de la guía de diccionarios)
# ============================================================
def buscar_por_id(id_buscado):
    registros   = leer_registros()
    encontrado  = None                          # Variable centinela

    for fila in registros:
        if fila["id"] == str(id_buscado):       # Comparamos como texto (CSV guarda strings)
            encontrado = fila

    return encontrado


# ============================================================
# FUNCIÓN: ACTUALIZAR ESTUDIANTE  →  UPDATE (el U del CRUD)
# Pide un ID, muestra los datos actuales y permite editarlos.
# Sobreescribe el CSV completo con el registro actualizado.
# ============================================================
def actualizar_estudiante():
    print("\n--- ACTUALIZAR ESTUDIANTE ---")
    id_buscado = input("ID del estudiante a actualizar: ").strip()

    # Primero verificamos que el estudiante exista
    estudiante = buscar_por_id(id_buscado)

    if estudiante is None:
        print(f"✗ No se encontró ningún estudiante con ID {id_buscado}.")
        return

    # Mostramos los datos actuales
    print(f"\nDatos actuales de ID {id_buscado}:")
    print(f"  Nombre       : {estudiante['nombre']}")
    print(f"  Apellido     : {estudiante['apellido']}")
    print(f"  Edad         : {estudiante['edad']}")
    print(f"  Nivel inglés : {estudiante['nivel_ingles']}")
    print("(Deja en blanco para conservar el valor actual)\n")

    # Pedimos nuevos valores — si el usuario no escribe nada, conservamos el actual
    nuevo_nombre       = input(f"Nuevo nombre       [{estudiante['nombre']}]: ").strip()
    nuevo_apellido     = input(f"Nuevo apellido     [{estudiante['apellido']}]: ").strip()
    nueva_edad         = input(f"Nueva edad         [{estudiante['edad']}]: ").strip()
    nuevo_nivel_ingles = input(f"Nuevo nivel inglés [{estudiante['nivel_ingles']}]: ").strip()

    # Si el usuario dejó el campo vacío, usamos el valor anterior (or hace eso)
    datos_actualizados = {
        "id"           : id_buscado,
        "nombre"       : nuevo_nombre       or estudiante["nombre"],
        "apellido"     : nuevo_apellido     or estudiante["apellido"],
        "edad"         : nueva_edad         or estudiante["edad"],
        "nivel_ingles" : nuevo_nivel_ingles or estudiante["nivel_ingles"]
    }

    # Leemos todos los registros y reescribimos el CSV completo
    todos = leer_registros()
    with open(ARCHIVO, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        for fila in todos:
            if fila["id"] == str(id_buscado):
                writer.writerow(datos_actualizados)   # Fila actualizada
            else:
                writer.writerow(fila)                  # Las demás sin cambios

    print(f"\n✓ Estudiante con ID {id_buscado} actualizado correctamente.")


# ============================================================
# FUNCIÓN: ELIMINAR ESTUDIANTE  →  DELETE (el D del CRUD)
# Pide un ID y reescribe el CSV omitiendo esa fila.
# ============================================================
def eliminar_estudiante():
    print("\n--- ELIMINAR ESTUDIANTE ---")
    id_buscado = input("ID del estudiante a eliminar: ").strip()

    # Verificamos que exista antes de intentar eliminar
    estudiante = buscar_por_id(id_buscado)

    if estudiante is None:
        print(f"✗ No se encontró ningún estudiante con ID {id_buscado}.")
        return

    confirmacion = input(
        f"¿Eliminar a {estudiante['nombre']} {estudiante['apellido']}? (s/n): "
    ).strip().lower()

    if confirmacion != "s":
        print("Operación cancelada.")
        return

    # Reescribimos el CSV excluyendo la fila con el ID indicado
    todos = leer_registros()
    with open(ARCHIVO, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        for fila in todos:
            if fila["id"] != str(id_buscado):    # Omitimos la fila a eliminar
                writer.writerow(fila)

    print(f"\n✓ Estudiante con ID {id_buscado} eliminado.")


# ============================================================
# FUNCIÓN: MOSTRAR MENÚ
# Imprime las opciones disponibles.
# ============================================================
def mostrar_menu():
    print("\n=============================")
    print("   CRUD ESTUDIANTES")
    print("=============================")
    print("  1. Crear estudiante")
    print("  2. Listar estudiantes")
    print("  3. Actualizar estudiante")
    print("  4. Eliminar estudiante")
    print("  5. Salir")
    print("=============================")


# ============================================================
# PROGRAMA PRINCIPAL
# Usamos una variable booleana como control del bucle,
# evitando "while True" y "break" según las reglas del curso.
# ============================================================
el_programa_continua = True

inicializar_archivo()   # Preparamos el archivo antes de comenzar

while el_programa_continua:
    mostrar_menu()
    opcion = input("Selecciona una opción: ").strip()

    if opcion == "1":
        crear_estudiante()
    elif opcion == "2":
        listar_estudiantes()
    elif opcion == "3":
        actualizar_estudiante()
    elif opcion == "4":
        eliminar_estudiante()
    elif opcion == "5":
        print("\nHasta luego. ¡Datos guardados en el CSV!\n")
        el_programa_continua = False   # El bucle termina en la siguiente evaluación
    else:
        print("✗ Opción inválida. Elige un número del 1 al 5.")