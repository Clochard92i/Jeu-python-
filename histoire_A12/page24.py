def page24(gamestate: dict) -> int :
    res: int = -2
    
    print("Le tunnel glisse beaucoup et est toujours plongé dans le noir")
    choix : str = input("Vous parvenez finalement à un nouvel embranchement, vous pouvez  1- aller à droite      2-aller tout droit      3- aller à gauche")
    if choix == "1" :
        res = 28
    elif choix == "2" :
        res =28
    elif choix =="3":
        res =25
    else :
        res =24
    return res