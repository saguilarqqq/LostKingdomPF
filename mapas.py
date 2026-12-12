def mover_jugador(mapa, jugador):
    movimiento = input("Mover (W/A/S/D): ").lower()

    nueva_fila = jugador["fila"]
    nueva_columna = jugador["columna"]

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

    #Configuración para que no se salga del mapa 5x5
    if not (0 <= nueva_fila < len(mapa) and
            0 <= nueva_columna < len(mapa[nueva_fila])):
        print("No puedes salir del mapa.")
        return
    
    if mapa[nueva_fila][nueva_columna] == "#":
        print("¡Oye, no eres un fantasma! Hay una pared, no puedes avanzar.")
    else:
        jugador["fila"] = nueva_fila
        jugador["columna"] = nueva_columna


mapa = [
    ["#", "#", "#", "#", "#"],
    ["#", ".", ".", ".", "#"],
    ["#", ".", "#", ".", "#"],
    ["#", ".", ".", ".", "#"],
    ["#", "#", "#", "#", "#"]
]
#print (mapa[1][1])

#Posición del jugador
jugador = {
    "fila": 1,
    "columna": 1
}

#Calcular nueva posición y comprobar la casilla

nueva_fila = jugador["fila"]
nueva_columna = jugador["columna"] + 1

if mapa[nueva_fila][nueva_columna] == "#":
    print("¡Oye!, es una pared, no eres un fantasma aún, no puedes avanzar.")

else: 
    jugador["columna"] = nueva_columna

print("Antes:", jugador)
mover_jugador(mapa, jugador)
print("Después:", jugador)

    