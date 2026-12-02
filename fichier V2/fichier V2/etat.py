import json
import random
with open("donnees/batiments.json", "r", encoding="utf-8") as f:
    batiments = json.load(f)
with open("donnees/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
with open("donnees/evenements.json", "r", encoding="utf-8") as f:
    evenements = json.load(f)
with open("donnees/tuto.json","r", encoding="utf-8") as f:
    tuto=json.load(f)


dimensions = {}
for bat in batiments:
    dimensions[bat["id"]] = bat["taille"]
dimensions["carte"] = config["taille_carte"]

action = config["actions"]
action_batiment = config["action_batiment"]
arbre = config["arbre_depart"]
ressources = config["ressources_depart"]
composteur = config["composteur_depart"]

dimensions = {}
symboles = {}
lvl_bats = {}
batiment_coordonne = {}
for bat in batiments:
    dimensions[bat["id"]] = bat["taille"]
    symboles[bat["id"]] = bat["symbole"]
    lvl_bats[bat["id"]] = bat["niveau"]
    batiment_coordonne[bat["id"]] = bat["coordonnées"]
dimensions["carte"] = config["taille_carte"]

carte = {}
obstacle = set()
for i in range(4):
    nombre1 = random.randint(0,9)
    nombre2 = random.randint(0,9)
    obstacle.add((nombre1, nombre2))
    carte[(nombre1,nombre2)] =" && "
