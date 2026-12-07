# pokedex.py
import os
import json
def verificar_o_crear_carpeta(nombre_carpeta="pokedex"):
    if not os.path.exists(nombre_carpeta):
        os.makedirs(nombre_carpeta)
    return nombre_carpeta

pokemon_prueba = {
    "nombre": "Pikachu",
    "peso": 6.0,
    "altura": 0.4
}

def guardar_pokemon_json(datos, nombre_archivo="pokemon_prueba.json", carpeta="pokedex"):
    carpeta = verificar_o_crear_carpeta(carpeta)
    ruta_archivo = os.path.join(carpeta, nombre_archivo)
    
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii= False)
        
        return ruta_archivo
    
ruta_guardada = guardar_pokemon_json(pokemon_prueba)
print(f"Archivo guardado en: {ruta_guardada}")

while True:
    try:
        pokemon = input("Introduce el nombre de un Pokémon: ").strip()

        # Validar que no esté vacío
        if pokemon == "":
            raise ValueError("No puedes dejar el campo vacío.")

        # Validar que no sean números
        if pokemon.isdigit():
            raise ValueError("Debes ingresar texto, no números.")

        # Validar caracteres prohibidos
        if not pokemon.replace(" ", "").isalpha():
            raise ValueError("El nombre contiene caracteres no permitidos.")

        print(f"✅ Pokémon encontrado: {pokemon.title()}")
        break

    except ValueError as error:
        print(f"x Error: {error}")

    except KeyboardInterrupt:
        print("\nx Operación cancelada por el usuario.")
        break

    finally:
        print("Sistema de búsqueda Pokémon activo.\n")