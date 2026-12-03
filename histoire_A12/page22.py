def page22(gamestate: dict) -> int :
    res: int = -2
    
    print("Alors que vous êtes déjà bien enfoncé dans la forêt vous voyez au loin un immense arbre qui se détache de la cime")
    choix : str = input("Vous pouvez alors: 1- vous rendre au pied de l'arbre      2- essayer de grimper l'abre      3- retourner sur vos pas à l'entrée de la forêt      4- continuer votre chemin")
    if choix == "1":
        res = 23
        print("Vous arrivez sous l'arbre et repérez une entrée dans son tronc dans laquelle vous vous engouffrez.")
        print("Cette voie vous mène à un complexe réseau de grotte dans les racines de l'arbre")
    elif choix == "2":
        print("Vous commencez à vous agripper à l'abre...")
        if gameState["inventaire"]["armure"]["id"] == "armure du combattant" :
            print("Vous êtes beaucoup trop lourd avec votre armure de combat et une branche cède sous votre poids")
            print("Vous tombez au sol et perdez 40 PV")
            res =23
        elif gameState["inventaire"]["armure"]["id"] == "armure éclaireur" :
            print("Vous parvenez à atteindre le haut de l'arbre grâce à votre agilité et observez la vue")
            print("De la haut vous distinguez l'entrée de la grotte de laquelle vous êtes partie, les montagnes au loin, et une rivière qui coule dans une vallée voisine, au coeur de la forêt vous voyez de la fumée")
            print("Vous finissez par redescendre au pied de l'arbre")
            res = 22
    elif choix == "3":
        res= 11
        ("Vous retournez sur vos pas")
    elif choix == "4":
        print("Vous continuez votre chemin et tombez nez à nez avec un immense feu de forêt causé par un dragon qui vous survole")
        res=27
    else:
        res =22
    return res