# Lost kingdom
# Creación de personaje
def crear_personaje():
    print("=" * 40)
    print("      CREACIÓN DE PERSONAJE")
    print("=" * 40)

    nombre = input("Ingresa el nombre de tu personaje: ")
    print()
    print(f"Bienvenido a Lost Kingdom,", nombre,"!")

    while True:
        print("Selecciona una clase: ")
        print()
        print("1. Guerrero")
        print("2. Mago")
        print("3. Arquero")

        try:
            clase = int(input())       
            if clase == 1:
                print("Has seleccionado guerrero")

                nombre_clase = "Guerrero"
                vida = 150
                ataque = 25 
                mana = 30

                break

            elif clase == 2:
                print("Has seleccionado Mago")

                nombre_clase = "Mago"
                vida = 90 
                ataque = 15
                mana = 100

                break

            elif clase == 3:
                print("Has seleccionado Arquero")

                nombre_clase = "Arquero"
                vida = 110
                ataque = 20
                mana = 60

                break

            else:
                print("Clase inválida, intente de nuevo")

        except ValueError:
            print("Debes ingresar un número válido")


    personaje = {
        "Nombre": nombre,
        "Clase": nombre_clase,
        "Vida": vida,
        "Ataque": ataque,
        "Mana": mana
    }

    print()
    print("===ATRIBUTOS DEL PERSONAJE===")
    print("Nombre:", personaje["Nombre"])
    print("Clase:", personaje["Clase"])
    print("Vida:", personaje["Vida"])
    print("Ataque:", personaje["Ataque"])
    print("Mana:", personaje["Mana"])

    return personaje


def iniciar_partida(personaje):
    print("Bienvenido a la aventura,", personaje["Nombre"])
    print("Tu clase es:", personaje["Clase"])
    print()
    print("Tu aventura está por comenzar")

# Menú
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
                print("Cargando partida...")
                
            elif opcion == 3:
                print("Gracias por jugar LOST KINGDOM")
                break
            
            else:
                print("Opción inválida")
            
        except ValueError:
            print("Debe ingresar un número válido.")
    
menu()
