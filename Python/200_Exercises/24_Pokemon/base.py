import requests

pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu").json()


# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
nameinput = input("Which pokemon would you like to learn about? ")
linkname = ("https://pokeapi.co/api/v2/pokemon/"+nameinput)
linktype = ("https://pokeapi.co/api/v2/type/13/")
pokemon2 = requests.get(linkname).json()

print(pokemon["name"])

print(pokemon2["name"])


