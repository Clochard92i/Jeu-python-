def page27(gamestate: dict) -> int :
    res: int = -2
    
    choix :str = input("En voyant le dragon qui vous survole vous décidez de  1- vous enfuir      2- vous jeter dans le feu     3- essayer d'attaquer le dragon")
    if choix == "1" :
        res = 11
        print("Vous prenez vos jambes à votre cou")
    elif choix == "2":
        print("Vous décidez de vous jeter dans le feu")
        if gameState["inventaire"]["armure"]["id"]== "armure dragon":
            gameState["vie"]+=30
            gameState["force"]+=50
            gameState["agilité"] +=30
            gameState["chance"]+= 20
            print("L'instinct du dragon vous guide vers une grotte")
            res = 100
        else:
            res =-1
            print("Le feu vous brûle mais le dragon vous laisse tranquille. Vous mourez rapidement du feu.")
    elif choix == "3" :
        if combat(gameState, "le dragon") is True:
            res =29
        print("Vous êtes parvenu à terrasser ce dragon vous sentez son énergie vous envahir et vous guider")
    else :
        res = 27
    return res
        

