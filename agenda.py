# PROYECTO JUNIOR: Agenda de Contactos
# Objetivo: Entender listas, diccionarios y bucles.

# 1. Creamos una lista vacía para guardar los contactos.
# Imagina que es una caja vacía donde iremos metiendo tarjetas de contactos.
contactos = []


def agregar_contacto():
    """Función para pedir datos y guardarlos"""
    print("\n--- Agregar Nuevo Contacto ---")
    nombre = input("Nombre del contacto: ")
    telefono = input("Teléfono: ")

    # Guardamos los datos en un DICCIONARIO (clave: valor)
    # Es como una ficha técnica: 'nombre' vale X, 'telefono' vale Y.
    nuevo_contacto = {'nombre': nombre, 'telefono': telefono}

    # Metemos esa ficha en nuestra caja (lista)
    contactos.append(nuevo_contacto)
    print(f"✅ Contacto {nombre} guardado exitosamente.")


def ver_contactos():
    """Función para mostrar todo lo que hay en la lista"""
    print("\n--- Lista de Contactos ---")

    # Si la lista está vacía, avisamos
    if len(contactos) == 0:
        print("📭 La agenda está vacía.")
    else:
        # Usamos un bucle FOR para recorrer la lista uno por uno
        for indice, contacto in enumerate(contactos):
            # Imprimimos bonito:
            print(f"{indice + 1}. Nombre: {contacto['nombre']} | Tel: {contacto['telefono']}")


def buscar_contacto():
    """Busca a alguien por su nombre"""
    print("\n--- Buscar Contacto ---")
    nombre_buscar = input("¿A quién buscas?: ")
    encontrado = False

    # Recorremos la lista buscando coincidencias
    for contacto in contactos:
        # .lower() sirve para que no importe si escriben en Mayúsculas o minúsculas
        if nombre_buscar.lower() in contacto['nombre'].lower():
            print(f"🔎 Encontrado: {contacto['nombre']} - {contacto['telefono']}")
            encontrado = True

    if not encontrado:
        print("❌ No encontré a nadie con ese nombre.")


def menu_principal():
    """El cerebro del programa: Muestra opciones y decide qué hacer"""
    while True:
        print("\n" + "=" * 30)
        print("   AGENDA PYTHON (Nivel Junior)")
        print("=" * 30)
        print("1. Agregar contacto")
        print("2. Ver todos")
        print("3. Buscar contacto")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ")

        if opcion == '1':
            agregar_contacto()
        elif opcion == '2':
            ver_contactos()
        elif opcion == '3':
            buscar_contacto()
        elif opcion == '4':
            print("¡Hasta luego! Cerrando agenda...")
            break  # Rompe el bucle 'while' y termina el programa
        else:
            print("⚠️ Opción no válida, intenta de nuevo.")


# Punto de arranque del programa
if __name__ == "__main__":
    menu_principal()