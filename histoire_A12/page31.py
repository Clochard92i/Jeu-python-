def page31(gamestate: dict) -> int :
    res: int = -2
    
    print("Vous décidez de vous jeter dans le feu")
        if gameState["inventaire"]["armure"]["id"]== "armure dargon":
            gameState["vie"]+=30
            gameState["force"]+=50
            gameState["agilité"] +=30
            gameState["chance"]+= 20
            res = 30
        else:
            res =-1
            print("Le feu vous brûle et vous mourez dans d'atroces souffrances")
    return res