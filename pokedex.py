import requests  # Importamos al "camarero" que trae los datos
import time


def buscar_pokemon(nombre):
    # 1. Definimos la URL (la dirección de la cocina)
    # Convertimos el nombre a minúsculas porque la API es estricta
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"

    print(f"🌐 Consultando datos de {nombre} en la nube...")

    try:
        # 2. Hacemos el pedido (GET)
        respuesta = requests.get(url)

        # 3. Verificamos si existe (Código 200 = OK)
        if respuesta.status_code == 200:
            # Convertimos la respuesta (JSON) a un Diccionario Python
            datos = respuesta.json()

            # Extraemos la información que nos interesa
            # Fíjate cómo navegamos dentro del diccionario
            nombre_pk = datos['name'].capitalize()
            id_pk = datos['id']
            peso = datos['weight'] / 10  # La API lo da en hectogramos
            altura = datos['height'] / 10  # La API lo da en decímetros

            # Tipos (puede tener más de uno, así que recorremos la lista)
            tipos = [t['type']['name'] for t in datos['types']]
            tipos_str = ", ".join(tipos).upper()

            # 4. Mostramos el resultado bonito
            print("\n" + "═" * 30)
            print(f"🌟 POKÉDEX: {nombre_pk} (#{id_pk})")
            print("═" * 30)
            print(f"⚡ Tipo(s): {tipos_str}")
            print(f"⚖️ Peso:    {peso} kg")
            print(f"📏 Altura:  {altura} m")

            # Habilidades (extra)
            habilidades = [h['ability']['name'] for h in datos['abilities']]
            print(f"🛠️ Habilidades: {', '.join(habilidades)}")
            print("═" * 30 + "\n")

        else:
            print("❌ Pokémon no encontrado. ¿Escribiste bien el nombre?")

    except Exception as e:
        print(f"Error de conexión: {e}")


def iniciar_pokedex():
    print("🔴 BIENVENIDO AL SISTEMA POKÉDEX 🔴")
    while True:
        seleccion = input("Ingresa el nombre de un Pokémon (o 'salir'): ")

        if seleccion.lower() == 'salir':
            print("Apagando Pokédex...")
            break

        buscar_pokemon(seleccion)


if __name__ == "__main__":
    iniciar_pokedex()