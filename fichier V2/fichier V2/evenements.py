from etat import evenements, arbre
import random

def intemperies():
    if arbre["jour"] <3:
        pre_evenement = evenements[4:]
    else:
        pre_evenement = evenements
    meteo = random.choice(pre_evenement)
    arbre["bar_de_vie"] += meteo["vie"]
    print(f"Météo : {meteo['nom']} ({meteo['vie']} vies)")



