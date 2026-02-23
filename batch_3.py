# 25 Dictionaries 
# capitals = {"USA": "Washington D.C.",
#             "Russia": "Moscow"}

# print(capitals.get("USA"))

# 37 List comprehensions

# doubles = [x*2 for x in range(1, 11)]
# print(doubles)

# 59 File detection
# import os 
# file_path = "test.txt"

# if os.path.exists(file_path):
#     print(f"The location '{file_path}' exists")
# else:
#     print(f"That location dosen't exist")


# 60 Writing files
txt_data = "I like pizza"
file_path = "output.txt"

with open(file_path, "w") as file:
    file.write("Hello world")

# 61 Reading files

# 65 Request API Data
import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = requests.get(url)
    
    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f"Failed to retrieve data {response.status_code}")
    

pokemon_name = "typhlosion"
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"Name: {pokemon_info["name"].capitalize()}")
    print(f"ID: {pokemon_info["id"]}")
    print(f"Height: {pokemon_info["height"]}")
    print(f"Weight: {pokemon_info["weight"]}")