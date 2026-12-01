from etat import arbre,config


def level_up():
    besoins = arbre["necessaire_lvl_up"]

    if besoins["eau"] > 0 or besoins["compost"] > 0:
        return

    arbre["lvl"] += 1
    besoins["eau"] = arbre["lvl"] * config["besoin_par_nv"]["eau"]
    besoins["compost"] = arbre["lvl"] * config["besoin_par_nv"]["compost"]
    print(f"NIVEAU {arbre['lvl']} ATTEINT !")
    print(f"Pour le niveau suivant : {besoins['eau']} d'eau et {besoins['compost']} de compost.")