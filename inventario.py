import json

def guardar_partida(personaje, archivo="partida_guardada.json"):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(personaje, f, indent=4, ensure_ascii=False)

def cargar_partida(archivo="partida_guardada.json"):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Lo sentimos, no has guardado ninguna partida :C")
        return None

def mostrar_inventario(personaje):
    inventario = personaje.get("Inventario", [])
    if not inventario:
        print("Que noob, el inventario está vacio") 
        return
    print("\n---Inventario---")
    for i, item in enumerate(inventario, start=1):
        print(f"{i}. {item}")

def agregar_item(personaje, item):
    personaje.setdefault("Inventario", []).append(item)
        

    