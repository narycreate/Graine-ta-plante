from etat import batiment_coordonne, lvl_bats, arbre, ressources, composteur
from interface import demander_entier
from carte import dico_carte

def condition_d_amelioration(x, ressource, stamina, coordonnée):
    assez_de_ressources = x > ressource
    assez_de_stamina = stamina - x - coordonnée[0]  - coordonnée[1]<0
    negatif = x<=0

    return assez_de_ressources or assez_de_stamina or negatif

def amelioration_batiment():
    bats =  list(lvl_bats.keys())
    print("Quel bâtiment voulez-vous améliorer ?")
    for i, itype in enumerate(lvl_bats):
        print(f"({i+1}) {itype}")

    x = demander_entier("→(0 pour annuler")
    while x!= 0 and (x < 1 or x > len(bats)):
        x =demander_entier("Numéro invalide, veuilliez-réessayer : ")
    if x==0:
        return
    nouveau_niveau = lvl_bats[bats[x-1]] + 1
    if nouveau_niveau > arbre["lvl"]:
        print("Désolé, un bâtiment ne peut pas dépasser le niveau de l'arbre.")
        return

    cout = 10 * nouveau_niveau
    if ressources["pommes"] < cout or ressources["stamina"] < cout:
        print(f"Il faut {cout} pommess et {cout} stamina.")
        return
    ressources["stamina"] -= cout
    ressources["pommes"] -= cout
    lvl_bats[bats[x-1]] = nouveau_niveau
    print(f"{bats[x-1]} a level up :{nouveau_niveau}")
    dico_carte()

def arroser():
    x  = demander_entier("Combien d'eau voulez-vous utiliser ?(0 pour annuler)")
    while x!=0 and condition_d_amelioration(x, ressources["eau"], ressources["stamina"], batiment_coordonne["puit"]):
        print("Vous n'avez pas assez d'eau ou de stamina")
        x = demander_entier("Veuillez réessayer (0 pour annuler): ")
    if x==0:
        return

    ressources["eau"] -= x
    arbre["necessaire_lvl_up"]["eau"] -= x
    if arbre["necessaire_lvl_up"]["eau"] < 0:
        arbre["necessaire_lvl_up"]["eau"] = 0
    ressources["stamina"] = ressources["stamina"] -x -batiment_coordonne["puit"][0] -batiment_coordonne["puit"][1]
    arbre["a_recu_eau"] = True

def composter():
    x  = demander_entier("Quelle quantité de compost voulez-vous utiliser? (0 pour annuler)")
    while x!=0 and condition_d_amelioration(x, ressources["compost"], ressources["stamina"], batiment_coordonne["composteur"]):
        print("Vous n'avez pas assez de compost ou de stamina")
        x = demander_entier(" Veuillez réessayer (0 pour annuler):")
    if x==0:
        return

    ressources["compost"] -= x
    arbre["necessaire_lvl_up"]["compost"] -= x
    if arbre["necessaire_lvl_up"]["compost"] < 0:
        arbre["necessaire_lvl_up"]["compost"] = 0
    ressources["stamina"] = ressources["stamina"] -x -batiment_coordonne["composteur"][0] - batiment_coordonne["composteur"][1]
    arbre["a_recu_compost"] = True

def lancer_compost(nombre_de_lots):
    if nombre_de_lots == 0:
        return
    distance_enclos = batiment_coordonne["enclos"][0]  +batiment_coordonne["enclos"][1]
    distance_champ = batiment_coordonne["champ"][0] +batiment_coordonne["champ"][1]
    if composteur["en_cours"]:
        print("Le composteur travaille déjà !")
        return

    if nombre_de_lots < 0:
        print("Il faut mettre au moins 1 lot.")
        return


    paille_requise = 10 * nombre_de_lots
    bouse_requise = 10 * nombre_de_lots
    stamina_requise = 5 * nombre_de_lots + distance_enclos + distance_champ

    # Vérification des jauges
    if  not (condition_d_amelioration(paille_requise, ressources["paille"], stamina_requise, batiment_coordonne["champ"]) or condition_d_amelioration(paille_requise, ressources["bouse"], stamina_requise, batiment_coordonne["enclos"])):
        ressources["paille"] -= paille_requise
        ressources["bouse"] -= bouse_requise

        composteur["en_cours"] = True
        composteur["jours_restants"] = 5
        composteur["compost_en_preparation"] = 20 * nombre_de_lots

        print(f"Lancé ! (-{paille_requise} paille, -{bouse_requise} bouse, -{stamina_requise} stamina). "
              f"Vous obtiendrez {composteur['compost_en_preparation']} compost dans 5 jours.")
    else:
        print(f"Pas assez de ressources ! Il faut {paille_requise} paille et {bouse_requise} bouse et {stamina_requise} stamina.")

    return ""