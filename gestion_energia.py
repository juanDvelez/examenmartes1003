# ============================================================
#   SISTEMA DE GESTIÓN DE USUARIOS Y CONSUMO ENERGÉTICO
#   Empresa de Servicios Públicos
#   Programación Básica en Python - Sin POO
# ============================================================

import random  # Para generar consumos aleatorios

# ─────────────────────────────────────────────
# LISTA GLOBAL donde se guardan los usuarios
# registrados en el sistema de login
# ─────────────────────────────────────────────
usuarios_registrados = []


# ============================================================
# FUNCIÓN 1: REGISTRAR USUARIO
# Permite crear un nuevo usuario con correo y contraseña
# ============================================================
def registrar_usuario():
    print("\n===== REGISTRO DE NUEVO USUARIO =====")

    # Pedimos el correo
    correo = input("Ingrese su correo: ").strip()

    # Verificamos que el correo no esté ya registrado
    for usuario in usuarios_registrados:
        if usuario["correo"] == correo:
            print("⚠ Ese correo ya está registrado.")
            return  # Salimos de la función sin registrar

    # Pedimos la contraseña
    password = input("Ingrese su contraseña: ").strip()

    # Creamos el diccionario del nuevo usuario
    nuevo_usuario = {
        "correo": correo,
        "password": password
    }

    # Lo agregamos a la lista de usuarios registrados
    usuarios_registrados.append(nuevo_usuario)

    print("✔ Usuario registrado exitosamente.")


# ============================================================
# FUNCIÓN 2: LOGIN
# Permite iniciar sesión con máximo 3 intentos
# ============================================================
def login():
    print("\n===== INICIO DE SESIÓN =====")

    intentos_maximos = 3
    intentos_usados = 0

    # Ciclo que permite hasta 3 intentos
    while intentos_usados < intentos_maximos:
        correo = input("Correo: ").strip()
        password = input("Contraseña: ").strip()

        # Buscamos el usuario en la lista
        usuario_encontrado = False
        for usuario in usuarios_registrados:
            if usuario["correo"] == correo and usuario["password"] == password:
                usuario_encontrado = True
                break  # Salimos del for porque ya encontramos al usuario

        if usuario_encontrado:
            print("✔ Login exitoso. ¡Bienvenido!")
            return True  # Login correcto
        else:
            intentos_usados += 1
            restantes = intentos_maximos - intentos_usados

            if restantes > 0:
                print(f"✘ Credenciales incorrectas. Intentos restantes: {restantes}")
            else:
                # Se acabaron los intentos
                print("🔒 Cuenta bloqueada temporalmente.")
                return False  # Login fallido

    return False  # Por seguridad, retornamos False


# ============================================================
# FUNCIÓN 3: GENERAR CONSUMOS
# Crea una lista de 30 números (KWH mensuales) para un usuario
# ============================================================
def generar_consumos(estrato):
    consumos = []

    # Según el estrato, el consumo base varía
    # Estrato 1-2: bajo consumo, Estrato 5-6: alto consumo
    if estrato <= 2:
        base_min, base_max = 50, 150
    elif estrato <= 4:
        base_min, base_max = 150, 350
    else:
        base_min, base_max = 300, 700

    # Generamos 30 valores de consumo mensual
    for i in range(30):
        consumo = random.randint(base_min, base_max)
        consumos.append(consumo)

    return consumos


# ============================================================
# FUNCIÓN 4: CREAR USUARIOS DEL SERVICIO
# Retorna una lista con 10 usuarios del servicio eléctrico
# ============================================================
def crear_usuarios_servicio():
    # Lista vacía que vamos a llenar con diccionarios
    usuarios = []

    # ------ Usuario 1 ------
    usuario1 = {
        "id": 1,
        "nombre": "Carlos Ramírez",
        "documento": 10234567,
        "estrato": 2,
        "consumoEnergetico": generar_consumos(2),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario1)

    # ------ Usuario 2 ------
    usuario2 = {
        "id": 2,
        "nombre": "María González",
        "documento": 20345678,
        "estrato": 4,
        "consumoEnergetico": generar_consumos(4),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario2)

    # ------ Usuario 3 ------
    usuario3 = {
        "id": 3,
        "nombre": "Andrés Torres",
        "documento": 30456789,
        "estrato": 1,
        "consumoEnergetico": generar_consumos(1),
        "estado": "SUSPENDIDO"
    }
    usuarios.append(usuario3)

    # ------ Usuario 4 ------
    usuario4 = {
        "id": 4,
        "nombre": "Luisa Hernández",
        "documento": 40567890,
        "estrato": 6,
        "consumoEnergetico": generar_consumos(6),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario4)

    # ------ Usuario 5 ------
    usuario5 = {
        "id": 5,
        "nombre": "Pedro Martínez",
        "documento": 50678901,
        "estrato": 3,
        "consumoEnergetico": generar_consumos(3),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario5)

    # ------ Usuario 6 ------
    usuario6 = {
        "id": 6,
        "nombre": "Ana López",
        "documento": 60789012,
        "estrato": 5,
        "consumoEnergetico": generar_consumos(5),
        "estado": "SUSPENDIDO"
    }
    usuarios.append(usuario6)

    # ------ Usuario 7 ------
    usuario7 = {
        "id": 7,
        "nombre": "Jorge Díaz",
        "documento": 70890123,
        "estrato": 2,
        "consumoEnergetico": generar_consumos(2),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario7)

    # ------ Usuario 8 ------
    usuario8 = {
        "id": 8,
        "nombre": "Sofía Castro",
        "documento": 80901234,
        "estrato": 4,
        "consumoEnergetico": generar_consumos(4),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario8)

    # ------ Usuario 9 ------
    usuario9 = {
        "id": 9,
        "nombre": "Camilo Vargas",
        "documento": 90123456,
        "estrato": 1,
        "consumoEnergetico": generar_consumos(1),
        "estado": "SUSPENDIDO"
    }
    usuarios.append(usuario9)

    # ------ Usuario 10 ------
    usuario10 = {
        "id": 10,
        "nombre": "Valentina Ríos",
        "documento": 11234567,
        "estrato": 3,
        "consumoEnergetico": generar_consumos(3),
        "estado": "ACTIVO"
    }
    usuarios.append(usuario10)

    return usuarios  # Devolvemos la lista completa


# ============================================================
# FUNCIÓN 5: MOSTRAR USUARIOS
# Muestra en pantalla todos los usuarios del servicio
# ============================================================
def mostrar_usuarios(usuarios_servicio):
    print("\n===== LISTA DE USUARIOS DEL SERVICIO =====")

    if len(usuarios_servicio) == 0:
        print("No hay usuarios registrados.")
        return

    # Recorremos cada usuario de la lista
    for usuario in usuarios_servicio:
        # Calculamos el consumo total sumando los 30 valores
        consumo_total = sum(usuario["consumoEnergetico"])

        print("-" * 45)
        print(f"  ID        : {usuario['id']}")
        print(f"  Nombre    : {usuario['nombre']}")
        print(f"  Documento : {usuario['documento']}")
        print(f"  Estrato   : {usuario['estrato']}")
        print(f"  Consumo   : {consumo_total} KWH (total 30 días)")
        print(f"  Estado    : {usuario['estado']}")

    print("-" * 45)
    print(f"  Total de usuarios: {len(usuarios_servicio)}")


# ============================================================
# FUNCIÓN 6: ORDENAR POR CONSUMO
# Ordena la lista de usuarios de menor a mayor consumo total
# Usamos el método de burbuja (bubble sort) manual
# para que sea comprensible en nivel básico
# ============================================================
def ordenar_por_consumo(usuarios_servicio):
    print("\n===== USUARIOS ORDENADOS POR CONSUMO (menor a mayor) =====")

    # Hacemos una copia de la lista para no alterar la original
    # Usamos una lista nueva y copiamos cada elemento
    lista_ordenada = []
    for u in usuarios_servicio:
        lista_ordenada.append(u)

    # ── Algoritmo de Burbuja (Bubble Sort) ──
    # Comparamos pares de usuarios y los intercambiamos si están al revés
    n = len(lista_ordenada)

    for i in range(n - 1):            # Pasadas por la lista
        for j in range(n - 1 - i):   # Comparaciones por pasada

            consumo_j = sum(lista_ordenada[j]["consumoEnergetico"])
            consumo_siguiente = sum(lista_ordenada[j + 1]["consumoEnergetico"])

            # Si el consumo actual es MAYOR que el siguiente, los intercambiamos
            if consumo_j > consumo_siguiente:
                # Intercambio (swap)
                temporal = lista_ordenada[j]
                lista_ordenada[j] = lista_ordenada[j + 1]
                lista_ordenada[j + 1] = temporal

    # Mostramos la lista ordenada
    posicion = 1
    for usuario in lista_ordenada:
        consumo_total = sum(usuario["consumoEnergetico"])
        print(f"  {posicion}. {usuario['nombre']} | Doc: {usuario['documento']} | Consumo: {consumo_total} KWH | Estado: {usuario['estado']}")
        posicion += 1


# ============================================================
# FUNCIÓN 7: BUSCAR USUARIO POR DOCUMENTO
# Recorre la lista buscando un documento específico
# ============================================================
def buscar_por_documento(usuarios_servicio):
    print("\n===== BUSCAR USUARIO POR DOCUMENTO =====")

    # Pedimos el documento a buscar
    try:
        documento_buscar = int(input("Ingrese el número de documento: "))
    except ValueError:
        print("⚠ Ingrese un número válido.")
        return

    # Recorremos la lista buscando el documento
    encontrado = False
    for usuario in usuarios_servicio:
        if usuario["documento"] == documento_buscar:
            consumo_total = sum(usuario["consumoEnergetico"])
            print("\n  ✔ Usuario encontrado:")
            print(f"  ID        : {usuario['id']}")
            print(f"  Nombre    : {usuario['nombre']}")
            print(f"  Documento : {usuario['documento']}")
            print(f"  Estrato   : {usuario['estrato']}")
            print(f"  Consumo   : {consumo_total} KWH (total 30 días)")
            print(f"  Estado    : {usuario['estado']}")
            encontrado = True
            break  # Ya encontramos al usuario, salimos del ciclo

    if not encontrado:
        print(f"  ✘ No se encontró ningún usuario con documento {documento_buscar}.")


# ============================================================
# FUNCIÓN 8: CAMBIAR ESTADO DEL USUARIO
# Permite activar o suspender un usuario buscándolo por documento
# ============================================================
def cambiar_estado(usuarios_servicio):
    print("\n===== CAMBIAR ESTADO DE USUARIO =====")

    try:
        documento_buscar = int(input("Ingrese el documento del usuario: "))
    except ValueError:
        print("⚠ Ingrese un número válido.")
        return

    # Buscamos al usuario en la lista
    for i in range(len(usuarios_servicio)):
        if usuarios_servicio[i]["documento"] == documento_buscar:
            usuario = usuarios_servicio[i]

            print(f"\n  Usuario: {usuario['nombre']}")
            print(f"  Estado actual: {usuario['estado']}")
            print("\n  Opciones:")
            print("  1. Cambiar a ACTIVO")
            print("  2. Cambiar a SUSPENDIDO")

            opcion = input("  Seleccione una opción: ").strip()

            if opcion == "1":
                usuarios_servicio[i]["estado"] = "ACTIVO"
                print(f"  ✔ Estado cambiado a ACTIVO.")
            elif opcion == "2":
                usuarios_servicio[i]["estado"] = "SUSPENDIDO"
                print(f"  ✔ Estado cambiado a SUSPENDIDO.")
            else:
                print("  ⚠ Opción no válida.")

            return  # Terminamos la función después de encontrar al usuario

    # Si llegamos aquí, no se encontró el usuario
    print(f"  ✘ No se encontró usuario con documento {documento_buscar}.")


# ============================================================
# FUNCIÓN 9: MENÚ PRINCIPAL
# Muestra las opciones disponibles tras el login exitoso
# ============================================================
def menu_principal(usuarios_servicio):
    print("\n¡Bienvenido al Sistema de Gestión Energética!")

    # Ciclo que mantiene el menú activo hasta que el usuario elija Salir
    continuar = True

    while continuar:
        print("\n" + "=" * 45)
        print("         MENÚ PRINCIPAL")
        print("=" * 45)
        print("  1. Mostrar usuarios")
        print("  2. Ordenar usuarios por consumo")
        print("  3. Buscar usuario por documento")
        print("  4. Cambiar estado del usuario")
        print("  5. Salir")
        print("=" * 45)

        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_usuarios(usuarios_servicio)

        elif opcion == "2":
            ordenar_por_consumo(usuarios_servicio)

        elif opcion == "3":
            buscar_por_documento(usuarios_servicio)

        elif opcion == "4":
            cambiar_estado(usuarios_servicio)

        elif opcion == "5":
            print("\n  👋 Cerrando sesión. ¡Hasta luego!")
            continuar = False  # Esto hace que el while se detenga

        else:
            print("  ⚠ Opción no válida. Intente de nuevo.")


# ============================================================
# PROGRAMA PRINCIPAL
# Aquí empieza la ejecución del programa
# ============================================================

print("=" * 50)
print("   SISTEMA DE SERVICIOS PÚBLICOS - ENERGÍA")
print("=" * 50)

# Paso 1: Crear los usuarios del servicio eléctrico
usuarios_servicio = crear_usuarios_servicio()

# Paso 2: Registrar al menos un usuario para poder hacer login
print("\nPrimero debe registrar un usuario para ingresar al sistema.")
registrar_usuario()

# Opción de registrar otro usuario
while True:
    respuesta = input("\n¿Desea registrar otro usuario? (s/n): ").strip().lower()
    if respuesta == "s":
        registrar_usuario()
    else:
        break  # Salimos del ciclo

# Paso 3: Intentar hacer login
acceso_concedido = login()

# Paso 4: Si el login fue exitoso, mostramos el menú principal
if acceso_concedido:
    menu_principal(usuarios_servicio)
else:
    # Si el login falló (cuenta bloqueada), terminamos el programa
    print("\nEl programa ha finalizado por seguridad.")
