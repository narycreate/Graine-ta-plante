from etat import ressources, action, action_batiment, dimensions, carte

def demander_entier(message):
    while True:
        texte = input(message)
        try:
            return int(texte)
        except ValueError:
            print("Ce n'est pas un nombre, réessaie.")

def afichage_des_ressources(dico):
    for i in dico.keys():
        print(f" {i} :{dico[i]}", end = " |")
    print()



def menu_principal(action_list):
    for i, iaction in enumerate(action_list):
        print(f"({i + 1}) {iaction}")

    x = demander_entier("Que voulez-vous faire ? ")
    while 0>x or x>len(action_list):
        x = demander_entier("Choix invalide, veuillez entrer un numéro de la liste.")

    return x


def maps_terminal():

    print("   ",end= "")
    for i in range(10):
        print(f" 0{i} ",end="")
    print()

    for y in range(dimensions["carte"]):
        ligne = [carte.get((x, y), " -- ") for x in range(dimensions["carte"])]
        print(f"{y})", "".join(ligne))

