import time
import OUTILS.masque import masque
def page54(gameState: dict) -> int:     #vallée 2
    res: int = -2

    print("\nEn faisant un tour des maisons afin de trouver un peu de nourriture, vous tombez sur une carte.")
    time.sleep(1)
    print("\nCette carte montre l'emplacement d'une caverne qui semble sacrée pour le peuple gobelin.")
    gameState["inventaire"]["carte"] = "carte de la vallée"
    gameState["inventaire"]["masque"]["durabilité"] -= 20
    print("\n1 - Continuer notre chemin   2 - Revenir sur nos pas")
    choix : str = input ("> ")
    if choix == "1":
        print("\nAprès une petite heure de marche, vous tombez sur l'entrée de la caverne.")
        print("\nAppuyez sur Entrée pour continuer...")
        input()
        res = 100
    elif choix == "2":
        res = 60
    else:
        res = 54
    masque(gameState)
    return res