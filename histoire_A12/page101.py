from OUTILS.masque import masque
def page101(gameState: dict) -> int:     
    res: int = -2
    print("Des orcs qui habitaient dans le camp vous remarquent et semblent s'énerver")
    print("Vous pouvez   1- essayer de parlementer      2- les affronter")
    choix : str= input(">")
    if choix == "1" :
        print("vous essayer de discuter avec eux mais aucun d'eux ne semblent réceptifs et ils vous attaquent")
        if combat(gameState, "les orcs") is True :
            res = 102
        elif combat(gameState, "les orcs") is False :
            res = -1
        else :
            print("ERREUR COMBAT")
    elif choix == "2":
        print("vous vous jeter sauvagement sur eux")
        if combat(gameState, "les orcs") is True :
            res = 102
        elif combat(gameState, "les orcs") is False :
            res = -1
        else :
            print("ERREUR COMBAT")
    else:
        res = 101
    masque(gameState)
    return res
        