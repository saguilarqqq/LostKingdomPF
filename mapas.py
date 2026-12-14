
from inventario import agregar_item


def mover_jugador(mapa, jugador, movimiento, personaje=None, evento_combate=None):

    nueva_fila = jugador["fila"]
    nueva_columna = jugador["columna"]

    movimiento = movimiento.lower().strip()

    if movimiento == "w":
        nueva_fila -= 1
    elif movimiento == "s":
        nueva_fila += 1
    elif movimiento == "a":
        nueva_columna -= 1
    elif movimiento == "d":
        nueva_columna += 1
    else:
        print("Movimiento no válido")
        return

    # Evitar salir del mapa
    if not (0 <= nueva_fila < len(mapa) and
            0 <= nueva_columna < len(mapa[nueva_fila])):
        print("No puedes salir del mapa.")
        return

    casilla = mapa[nueva_fila][nueva_columna]

    # Evitar atravesar paredes
    if casilla == "#":
        print("¡Hay una pared! No puedes avanzar.")
        return

    # Mover jugador
    jugador["fila"] = nueva_fila
    jugador["columna"] = nueva_columna

    # Encontrar tesoros
    if casilla == "T":

        tesoro = "Poción de vida"
        print(f"¡Encontraste un tesoro! Obtuviste: {tesoro}")

        if personaje is not None:
            agregar_item(personaje, tesoro)

        mapa[nueva_fila][nueva_columna] = "."

    elif casilla == "M":

        tesoro = "Poción de maná"
        print(f"¡Encontraste un tesoro! Obtuviste: {tesoro}")

        if personaje is not None:
            agregar_item(personaje, tesoro)

        mapa[nueva_fila][nueva_columna] = "."
    # Encontrar enemigos
    enemigos_mapa = {
        "G": 1,
        "S": 2,
        "L": 3
    }

    if casilla in enemigos_mapa:

        print("¡CUIDADO! ¡Un enemigo apareció!")

        if evento_combate is not None:

            victoria = evento_combate(
                personaje,
                enemigos_mapa[casilla]
            )

            # Eliminar enemigo si fue derrotado
            if victoria:
                mapa[nueva_fila][nueva_columna] = "."


def mostrar_mapa(mapa, jugador, personaje=None):

    emojis = {
    "#": "🧱",
    ".": "🟩",
    "T": "💎",
    "M": "🔮",
    "G": "👺",  
    "S": "💀",
    "L": "🐺"
}

    # Emoji del jugador según su clase
    jugador_emoji = "🧙"

    if personaje is not None:
        clases = {
            "Guerrero": "⚔️",
            "Mago": "🧙",
            "Arquero": "🏹"
        }

        jugador_emoji = clases.get(personaje["Clase"], "🧙")

    print("\n========== MAPA ==========\n")

    for i in range(len(mapa)):
        for j in range(len(mapa[i])):

            if i == jugador["fila"] and j == jugador["columna"]:
                print(jugador_emoji, end=" ")
            else:
                print(emojis.get(mapa[i][j], "❓"), end=" ")

        print()

    print("\n==========================\n")


def explorar(mapa, jugador, personaje=None, evento_combate=None):

    while True:

        # Comprobar si el personaje sigue vivo
        if personaje is not None and personaje["Vida"] <= 0:
            print("No puedes continuar explorando.")
            break

        mostrar_mapa(mapa, jugador, personaje)

        movimiento = input(
            "Mover (W/A/S/D) o Q para salir: "
        ).lower().strip()

        if movimiento == "q":
            print("Saliste de la partida, vuelve pronto.")
            break

        mover_jugador(
            mapa,
            jugador,
            movimiento,
            personaje,
            evento_combate
        )


def obtener_mapa(numero):

    if numero == 1:
        return mapa_1
    elif numero == 2:
        return mapa_2
    else:
        print("El número de mapa no existe")
        return None


mapa_1 = [
    ["#", "#", "#", "#", "#"],
    ["#", ".", "G", ".", "#"],
    ["#", ".", "#", ".", "#"],
    ["#", "M", ".", "T", "#"],
    ["#", "#", "#", "#", "#"]
]

mapa_2 = [
    ["#", "#", "#", "#", "#", "#", "#", "#"],
    ["#", ".", "G", ".", "S", "#", "#", "#"],
    ["#", "#", ".", "#", ".", ".", "#", "#"],
    ["#", "#", "L", "#", "#", "#", ".", "#"],
    ["#", "#", ".", ".", ".", "#", ".", "#"],
    ["#", "#", "#", "#", ".", ".", ".", "#"],
    ["#", "T", ".", "M", "S", "#", "#", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "#"]
]