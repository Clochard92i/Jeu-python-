def page25(gamestate: dict) -> int :
    res: int = -2
    
    print("Le tunnel glisse toujours beaucoup mais vous arrivez au bout de celui-ci")
    choix : str = input("Un nouvel embranchement s'offre à vous vous pouvez  1- aller tout droit      2- aller à gauche")
    if choix == "1":
        res = 28
    elif choix == "2" :
        res = 26
    else :
        res = 25
    return res
        
