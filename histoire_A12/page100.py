from OUTILS.masque import masque
def page100(gameState: dict) -> int:
    res: int = -2
    print("\nVous entrez dans la grotte et vous y enfoncez, une lueur au fond de celle ci vous attire mais en vous approchant vous tombez sur une épée rouillée à vos pieds")
    print("Vous pouvez   1- Ramasser l'épée rouillée      2- Continuer votre chemin sans y prêter attention")
    choix : str = input(">")
    if choix1 == "1" :
        gameState["inventaire"]["arme"]= {"id" : "épée rouillée", "atk" : {"dégat" :10,  "nom" : "coup de pied"} ,
                                                                    "atkspé" : {"dégat" : 1, "nom" : "boule de feu"},
                                                                    "atkult" : {"dégat" : 20, "nom" : "doigt dans l'oeil", "max" : 1}}
        res = 107
    elif choix1 == "2":
        res = 107
    else :
        res = 100
    masque(gameState)
    return res
        