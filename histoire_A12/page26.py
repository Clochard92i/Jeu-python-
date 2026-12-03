def page26(gamestate: dict) -> int :
    res: int = -2

    print("Cela fait maitenant plusieurs heures que vous parcrourez ces longs tunnels boueux dans le noir. Vous commencez à devenir fou")
    print("Au loin vous entendez des échos parcourir les tunnels alors que vous tombez sur encore un autre embranchement")
    choix : str = input("Vous pouvez  1- aller tout droit      2- aller à gauche      3- aller à droite")
    if choix == "1":
        res = 100
    elif choix == "2" or "3":
        res =28
    else :
        res = 26
    return res
