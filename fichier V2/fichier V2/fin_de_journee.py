from etat import ressources, arbre, composteur, lvl_bats
from evenements import intemperies
from level_up import level_up


def production_ressources(batiment):
    x = lvl_bats[batiment]*5
    return x


def fin_de_journee():
    print("\n###################la journée est finie################### ")
    ressources["eau"] += production_ressources("puit")
    ressources["paille"] += production_ressources("champ")
    ressources["bouse"] += production_ressources("enclos")
    arbre["jour"] += 1
    print(f"Production : +{production_ressources('champ')} paille, +{production_ressources('enclos')} bouse, +{production_ressources('puit')} eau.")
    if composteur["en_cours"]:
        composteur["jours_restants"] -= 1
        if composteur["jours_restants"] == 0:
            composteur["en_cours"] = False
            ressources["compost"] += composteur["compost_en_preparation"]
            print(f"Composteur terminé : +{composteur['compost_en_preparation']} compost !")
            composteur["compost_en_preparation"] = 0
        else:
            print(f"Composteur : encore {composteur['jours_restants']} jour(s) d'attente.")

    intemperies()
    if not (arbre["a_recu_eau"] and arbre["a_recu_compost"]):
        arbre["bar_de_vie"] -= 1
        print(f"L'arbre n'a pas été nourri ! (-1 PV -> {arbre['bar_de_vie']} PV restants)")
    else:
        pommes = 5 * arbre["lvl"]
        ressources["pommes"] += pommes
        print(f"L'arbre est bien nourri, il garde tous ses PV et produit {pommes} pommes. ")

    arbre["a_recu_eau"] = False
    arbre["a_recu_compost"] = False
    level_up()
    print(f"[Jour {arbre['jour']}] PV : {arbre['bar_de_vie']} | niveau : {arbre['lvl']} ", end="")
    print(f"| besoin eau : {arbre['necessaire_lvl_up']['eau']} ", end = "")
    print(f"| besoin compost : {arbre['necessaire_lvl_up']['compost']}")
    ressources["stamina"] = 100
#verifier si l'arbre a ete nourri et tout
