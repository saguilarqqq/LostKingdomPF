def mover_jugador(mapa, jugador, movimiento):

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

def mostrar_mapa(mapa, jugador):
    for i in range(len(mapa)):
        for j in range(len(mapa[i])):
            if i == jugador["fila"] and j == jugador["columna"]:
                print("P", end= " ")
            else:
                print(mapa[i][j], end=" ")
        print ()

def explorar(mapa, jugador):

    while True:
        mostrar_mapa(mapa, jugador)
        movimiento = input("Mover (W/A/S/D) o Q para salir): ").lower()
        if movimiento == "q":
                    print("Saliste de la partida, vuelve pronto.")
                    break
        mover_jugador(mapa, jugador, movimiento)
        

    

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

explorar(mapa, jugador)

    