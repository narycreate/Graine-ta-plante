from interface import demander_entier, maps_terminal
from etat import batiment_coordonne, lvl_bats, dimensions, carte, ressources, symboles, obstacle


def dico_carte():
    for nom, (x_dep, y_dep) in batiment_coordonne.items():
        for dy in range(dimensions[nom][1]):
            for dx in range(dimensions[nom][0]):
                carte[(x_dep + dx, y_dep + dy)] = f" {nom[0].upper()}{lvl_bats[nom]} " if (dx == 0 and dy == 0) else " ## "
    for i in obstacle:
        carte[i] = " && "


def cases_occupees(nom, x, y):
    cases = set()
    for dy in range(dimensions[nom][1]):
        for dx in range(dimensions[nom][0]):
            cases.add((x + dx, y + dy))
    return cases


def verifier_placement(nom, x, y, deja_places):

    largeur, hauteur = dimensions[nom]

    if x < 0 or y < 0 or x + largeur > dimensions["carte"] or y + hauteur >  dimensions["carte"]:
        return False, (f"Le {nom} sort de la map. x doit être entre 0 et { dimensions["carte"] - largeur} "
                       f"et y entre 0 et {dimensions["carte"] - hauteur}.")

    nouvelles_cases = cases_occupees(nom, x, y)
    if nouvelles_cases & obstacle:
        return False, "votre batiment chevauche une pierre"
    for autre, coords in deja_places.items():
        if autre == nom:
            continue

        ax, ay = coords
        if nouvelles_cases & cases_occupees(autre, ax, ay):
            return False, f"Le {nom} chevauche le {autre}."

    return True, ""


def placer_bat():
    for batiment in list(batiment_coordonne.keys()):
        maps_terminal()
        largeur, hauteur = dimensions[batiment]
        print(f"\nLe {batiment} fait {largeur} cases de large et {hauteur} cases de haut.")
        valide = False
        while not valide:
            x = demander_entier(f"Coordonnée en abscisse du {batiment} : ")
            y = demander_entier(f"Coordonnée en ordonnée du {batiment} : ")

            valide, message = verifier_placement(batiment, x, y, batiment_coordonne)
            if not valide:
                print(message)

        batiment_coordonne[batiment] = (x, y)
        print(f"{batiment} placé en ({x}, {y})")
        dico_carte()

def deplacer_bat():
    print("Quel bâtiment voulez-vous déplacer ? (Fais attention cela coûte de la stamina)")
    for i,nom in enumerate(batiment_coordonne.keys()):
        print(f"({i+1}) {nom} : {batiment_coordonne[nom]}")
    print(f"({len(batiment_coordonne)+1}) réinitialiser toutes les positions")

    print("0 pour annuler")
    choix = demander_entier("→ ")
    while choix!=0 and(choix < 1 or choix > len(batiment_coordonne)+1):
        choix = demander_entier("Numéro invalide, veuilliez réessayer : ")
    if choix==0:
        return
    if choix == len(batiment_coordonne)+1:
        stamina_a_utilise = 0
        for i in batiment_coordonne.values():
            stamina_a_utilise += i[0] + i[1]
        print(f"Réinitialiser coûte {stamina_a_utilise} stamina.")
        if ressources["stamina"] - stamina_a_utilise < 0 :
            print(f"Il faut {stamina_a_utilise} stamina pour réinitialiser, vous en avez {ressources['stamina']}.")
            return
        else:
            ressources["stamina"] -= stamina_a_utilise
            for nom in batiment_coordonne:
                batiment_coordonne[nom] = (-67, -67)
            carte.clear()
            placer_bat()

    else:
        batiment = list(batiment_coordonne.keys())[choix-1]
        ancienx, ancieny = batiment_coordonne[batiment]
        largeur, hauteur = dimensions[batiment]

        print(f"\nLe {batiment} fait {largeur} cases de large et {hauteur} cases de haut.")
        valide = False
        stamina_a_utilise = 0
        manque_de_stamina = False
        while not valide  or manque_de_stamina:
            x = demander_entier(f"Coordonnée en abscisse du {batiment} : ")
            y = demander_entier(f"Coordonnée en ordonnée du {batiment} : ")
            stamina_a_utilise = abs(x - ancienx) + abs(y - ancieny)
            manque_de_stamina = ressources["stamina"] < stamina_a_utilise
            valide, message = verifier_placement(batiment, x, y, batiment_coordonne)
            if not valide:
                print(message)
            elif ressources["stamina"] - stamina_a_utilise < 0 :
                print(f"imposible de deplacer le {batiment}")
                print(f"vous avez besoin de {stamina_a_utilise} pour deplacer {batiment} ")

        batiment_coordonne[batiment] = (x, y)
        ressources["stamina"] -= stamina_a_utilise
        print(f"{batiment} deplacé en ({x}, {y}) pour {stamina_a_utilise} stamina")
        carte.clear()
        dico_carte()

