from etat import arbre, action, action_batiment, ressources, tuto
from interface import menu_principal, maps_terminal, afichage_des_ressources, demander_entier
from batiments import arroser, composter, lancer_compost, amelioration_batiment
from fin_de_journee import fin_de_journee
from carte import placer_bat, deplacer_bat

print(tuto["bienvenue"])
print('Voulez-vous suivre le tutoriel ? ')
reponse = input("Si oui tapez 'o',si non tapez n'importe quelle autre touche du clavier")


if reponse == "o":
    print(tuto["but"])


    print(tuto["consigne_1"])
    placer_bat()

    # arroser (imposé)
    maps_terminal()
    afichage_des_ressources(ressources)
    print(tuto["consigne_2"])
    x = menu_principal(action)
    while x != 1:
        print(tuto["erreur"])
        x = menu_principal(action)
    arroser()

    # composter (imposé)
    afichage_des_ressources(ressources)
    print(tuto["consigne_3"])
    x = menu_principal(action)
    while x != 2:
        print(tuto["erreur"])
        x = menu_principal(action)
    composter()

    # Fin du tutoriel
    print(tuto["fin_journée"])
    print(tuto["letsgo"])
else:
    placer_bat()

while arbre["bar_de_vie"] > 0:
    maps_terminal()
    afichage_des_ressources(ressources)

    x = menu_principal(action)-1
    y = 0
    match x:
        case 0 : arroser()
        case 1 : composter()
        case 2 : y = menu_principal(action_batiment)
        case 3 : fin_de_journee()
        case 4 :
            break

    match y:
        case 1 : amelioration_batiment()
        case 2 :
            choix = demander_entier("Combien de lots de 10 voulez-vous composter ? (0 pour annuler) ")
            lancer_compost(choix)
        case 3 : deplacer_bat()

    if ressources["stamina"] <= 0:
        print("Vous n'avez plus de stamina, vous devez allez vous reposer et finir la journée")
        fin_de_journee()

if arbre["bar_de_vie"] <= 0:
    print(f"Ton arbre est mort en {arbre['jour']}jours ... Game over.")
else:
    print("Vous avez give up! C'est pas bien")
### creer un batiment artefact qui donne un boost a un certain batiment et pour que le boost soit actif il fautpayaer un certain nombre de pommes

print("voici votre score ")
print("############## Voici votre score #################")
print(f"nombre de jour: {arbre["jour"]}")
for i in ressources.keys():
    print(f"{i} : {ressources[i]}")
    print("-----------------------------")
for i in arbre[:3]:
    print(f"{i} : {arbre[i]}")
    print("-----------------------------")
