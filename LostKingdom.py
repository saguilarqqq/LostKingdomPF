
# Lost kingdom

# Importar mapas
from mapas import obtener_mapa, explorar

# Importar inventario
from inventario import mostrar_inventario, guardar_partida, cargar_partida


# Creación de personaje
def crear_personaje():
    print("=" * 40)
    print("      CREACIÓN DE PERSONAJE")
    print("=" * 40)

    nombre = input("Ingresa el nombre de tu personaje: ")
    print()
    print(f"Bienvenido a Lost Kingdom, {nombre}!")

    while True:
        print("Selecciona una clase:")
        print()
        print("1. Guerrero")
        print("2. Mago")
        print("3. Arquero")

        try:
            clase = int(input())

            if clase == 1:
                print("Has seleccionado Guerrero")
                nombre_clase = "Guerrero"
                habilidad = "Golpe poderoso"
                coste_habilidad = 10
                vida = 150
                ataque = 25
                mana = 30
                break

            elif clase == 2:
                print("Has seleccionado Mago")
                nombre_clase = "Mago"
                habilidad = "Bola de fuego"
                coste_habilidad = 25
                vida = 90
                ataque = 15
                mana = 100
                break

            elif clase == 3:
                print("Has seleccionado Arquero")
                nombre_clase = "Arquero"
                habilidad = "Flecha precisa"
                coste_habilidad = 15
                vida = 110
                ataque = 20
                mana = 60
                break

            else:
                print("Clase inválida, intente de nuevo.")

        except ValueError:
            print("Debes ingresar un número válido.")

    personaje = {
        "Nombre": nombre,
        "Clase": nombre_clase,
        "Vida": vida,
        "Vida máxima": vida,
        "Ataque": ataque,
        "Mana": mana,
        "Mana máximo": mana,
        "Nivel": 1,
        "Experiencia": 0,
        "Habilidad": habilidad,
        "coste_habilidad": coste_habilidad,
        "Inventario": []
    }

    print()
    print("=== ATRIBUTOS DEL PERSONAJE ===")
    print("Nombre:", personaje["Nombre"])
    print("Clase:", personaje["Clase"])
    print("Habilidad:", personaje["Habilidad"])
    print("Vida:", personaje["Vida"])
    print("Ataque:", personaje["Ataque"])
    print("Maná:", personaje["Mana"])
    print("Nivel:", personaje["Nivel"])
    print("Inventario:", personaje["Inventario"])

    return personaje


# Creación de enemigos
def crear_enemigo(tipo):

    if tipo == 1:
        enemigo = {
            "nombre": "Goblin",
            "vida": 80,
            "vida máxima": 80,
            "ataque": 10,
            "experiencia": 30
        }

    elif tipo == 2:
        enemigo = {
            "nombre": "Esqueleto",
            "vida": 100,
            "vida máxima": 100,
            "ataque": 15,
            "experiencia": 45
        }

    elif tipo == 3:
        enemigo = {
            "nombre": "Lobo",
            "vida": 60,
            "vida máxima": 60,
            "ataque": 20,
            "experiencia": 25
        }

    else:
        print("Tipo de enemigo no válido.")
        return None

    return enemigo


# Funciones de la partida

def usar_habilidad(personaje):

    habilidad = personaje["Habilidad"]
    mana = personaje["Mana"]
    coste = personaje["coste_habilidad"]

    print("Usando", habilidad)

    if mana >= coste:
        personaje["Mana"] -= coste
        print("¡Habilidad usada correctamente!")
        print("Maná restante:", personaje["Mana"])

    else:
        print("¡Maná insuficiente!")


def recuperar_vida(personaje, cantidad):

    personaje["Vida"] += cantidad

    if personaje["Vida"] > personaje["Vida máxima"]:
        personaje["Vida"] = personaje["Vida máxima"]


def usar_pocion(personaje):

    inventario = personaje["Inventario"]

    if "Poción de vida" not in inventario:
        print("No tienes pociones de vida.")
        return False

    if personaje["Vida"] >= personaje["Vida máxima"]:
        print("¡Ya tienes la vida al máximo!")
        return False

    inventario.remove("Poción de vida")

    recuperar_vida(personaje, 30)

    print("¡Has utilizado una poción de vida!")
    print("Recuperaste 30 puntos de vida.")
    print("Vida actual:", personaje["Vida"])

    return True

def usar_pocion_mana(personaje):

    inventario = personaje["Inventario"]

    if "Poción de maná" not in inventario:
        print("No tienes pociones de maná.")
        return False

    if personaje["Mana"] >= personaje["Mana máximo"]:
        print("¡Ya tienes el maná al máximo!")
        return False

    inventario.remove("Poción de maná")

    recuperar_mana(personaje, 30)

    print("¡Has utilizado una poción de maná!")
    print("Recuperaste 30 puntos de maná.")
    print("Maná actual:", personaje["Mana"])

    return True

def recuperar_mana(personaje, cantidad):

    personaje["Mana"] += cantidad

    if personaje["Mana"] > personaje["Mana máximo"]:
        personaje["Mana"] = personaje["Mana máximo"]


def ganar_experiencia(personaje, cantidad):

    personaje["Experiencia"] += cantidad

    print(
        f"Ganaste {cantidad} puntos de experiencia. "
        f"(EXP actual: {personaje['Experiencia']}/100)"
    )

    while personaje["Experiencia"] >= 100:

        personaje["Experiencia"] -= 100
        personaje["Nivel"] += 1

        personaje["Vida máxima"] += 10
        personaje["Vida"] += 10

        personaje["Ataque"] += 15

        personaje["Mana máximo"] += 15
        personaje["Mana"] += 15

        print("¡Subiste de nivel!")
        print("¡Un paso más hacia la salida! Creo.")

        print(
            f"Nivel {personaje['Nivel']} | "
            f"Vida máx: {personaje['Vida máxima']} | "
            f"Ataque: {personaje['Ataque']} | "
            f"Maná máx: {personaje['Mana máximo']}"
        )


def atacar_enemigo(personaje, enemigo):

    daño = personaje["Ataque"]

    enemigo["vida"] -= daño

    if enemigo["vida"] < 0:
        enemigo["vida"] = 0

    print()
    print(personaje["Nombre"], "atacó a", enemigo["nombre"])
    print("Daño causado:", daño)
    print("Vida restante del enemigo:", enemigo["vida"])


def turno_enemigo(personaje, enemigo):

    daño = enemigo["ataque"]

    personaje["Vida"] -= daño

    if personaje["Vida"] < 0:
        personaje["Vida"] = 0

    print()
    print(enemigo["nombre"], "atacó a", personaje["Nombre"])
    print("Daño causado:", daño)
    print("Tu vida restante es:", personaje["Vida"])


# Sistema de combate
def combate(personaje, enemigo):

    print()
    print("=" * 40)
    print("          ¡COMIENZA EL COMBATE!")
    print("=" * 40)

    print(personaje["Nombre"], "vs", enemigo["nombre"])

    while personaje["Vida"] > 0 and enemigo["vida"] > 0:

        print()
        print("Tu vida:", personaje["Vida"])
        print("Vida del enemigo:", enemigo["vida"])

        print()
        print("1. Ataque normal")
        print("2. Usar habilidad")
        print("3. Usar poción de vida")
        print("4. Usar poción de maná")
        print("5. Huir")

        try:
            opcion = int(input("Selecciona una acción: "))

            if opcion == 1:

                atacar_enemigo(personaje, enemigo)

            elif opcion == 2:

                mana_anterior = personaje["Mana"]

                usar_habilidad(personaje)

                if personaje["Mana"] < mana_anterior:

                    enemigo["vida"] -= personaje["Ataque"] * 2

                    if enemigo["vida"] < 0:
                        enemigo["vida"] = 0

                    print("¡Tu habilidad causó daño!")
                    print("Vida del enemigo:", enemigo["vida"])

                else:
                    continue

            elif opcion == 3:

                pocion_usada = usar_pocion(personaje)

                if not pocion_usada:
                    continue

            elif opcion == 4:

                pocion_usada = usar_pocion_mana(personaje)

                if not pocion_usada:
                    continue

            elif opcion == 5:

                confirmar = input("¿Estás seguro de que quieres huir? (s/n): ").lower()

                if confirmar == "s":
                    print("Has huido del combate.")
                    return False

                elif confirmar == "n":
                    print("¡Continúa el combate!")
                    continue

                else:
                    print("Respuesta no válida.")
                    continue

            else:

                print("Opción inválida.")
                continue

            if enemigo["vida"] > 0:
                turno_enemigo(personaje, enemigo)

        except ValueError:
            print("Debes ingresar un número válido.")

    if personaje["Vida"] <= 0:

        print("Has sido derrotado...")
        return False

    elif enemigo["vida"] <= 0:

        print()
        print("¡Has derrotado a", enemigo["nombre"], "!")

        ganar_experiencia(personaje, enemigo["experiencia"])

        print("Experiencia obtenida:", enemigo["experiencia"])
        print("Experiencia total:", personaje["Experiencia"])

        return True


# Evento de combate en el mapa
def evento_combate(personaje, tipo_enemigo):

    enemigo = crear_enemigo(tipo_enemigo)

    if enemigo is not None:
        return combate(personaje, enemigo)

    return False


# Menú de aventura

def menu_partida(personaje):

    jugador_mapa = {
        "fila": 1,
        "columna": 1
    }

    while True:

        print()
        print("=" * 40)
        print("          MENÚ DE AVENTURA")
        print("=" * 40)
        print("1. Ver atributos")
        print("2. Explorar mapa")
        print("3. Ver inventario")
        print("4. Guardar partida")
        print("5. Salir de la partida")

        try:
            opcion = int(input("Selecciona una opción: "))

            if opcion == 1:

                print("\n=== ATRIBUTOS ===")
                print("Nombre:", personaje["Nombre"])
                print("Clase:", personaje["Clase"])
                print("Vida:", personaje["Vida"], "/", personaje["Vida máxima"])
                print("Ataque:", personaje["Ataque"])
                print("Maná:", personaje["Mana"], "/", personaje["Mana máximo"])
                print("Nivel:", personaje["Nivel"])
                print("Experiencia:", personaje["Experiencia"])
                print("Habilidad:", personaje["Habilidad"])

            elif opcion == 2:

                print("\nSelecciona un mapa:")
                print("1. Mapa 1 (5X5)")
                print("2. Mapa 2 (8X8)")

                try:
                    num_mapa = int(input("Número de mapa: "))

                    mapa_actual = obtener_mapa(num_mapa)

                    if mapa_actual is not None:

                        if not (
                            0 <= jugador_mapa["fila"] < len(mapa_actual)
                            and 0 <= jugador_mapa["columna"] < len(mapa_actual[jugador_mapa["fila"]])
                        ) or mapa_actual[jugador_mapa["fila"]][jugador_mapa["columna"]] == "#":

                            jugador_mapa["fila"] = 1
                            jugador_mapa["columna"] = 1

                        explorar(
                            mapa_actual,
                            jugador_mapa,
                            personaje,
                            evento_combate
                        )

                except ValueError:
                    print("Debes ingresar un número válido.")

            elif opcion == 3:

                mostrar_inventario(personaje)

            elif opcion == 4:

                guardar_partida(personaje)
                print("¡Partida guardada!")

            elif opcion == 5:

                print("Saliendo de la aventura...")
                break

            else:

                print("Opción inválida.")

        except ValueError:
            print("Debes ingresar un número válido.")

# Inicio de partida
def iniciar_partida(personaje):

    print("Bienvenido a la aventura,", personaje["Nombre"])
    print("Tu clase es:", personaje["Clase"])
    print()
    print("Tu aventura está por comenzar")

    menu_partida(personaje)


# Menú principal
def menu():

    while True:

        print("=" * 40)
        print("              LOST KINGDOM")
        print("=" * 40)

        print()
        print("1. Nueva partida")
        print("2. Cargar partida")
        print("3. Salir")
        print()

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 1:

                personaje = crear_personaje()
                iniciar_partida(personaje)

            elif opcion == 2:

                personaje = cargar_partida()

                if personaje is not None:
                    iniciar_partida(personaje)

            elif opcion == 3:

                print("Gracias por jugar LOST KINGDOM")
                break

            else:

                print("Opción inválida.")

        except ValueError:
            print("Debe ingresar un número válido.")


menu()
