def page21(gamestate: dict) -> int :
    res: int = -2
    
    print("Vous vous approchez de cet objet bleu et constatez qu'il ne s'agit que d'un fruit, vous le prenez prudemment en main")
    choix : str = input("Vous pouvez alors 1- Le manger maitenant      2- Le mettre dans votre sac      3- Le jeter")
    if choix =="1" :
        Gamestate["vie"] -= 10
        Gamestate["force"] += 5
        print("Vous vous sentez malade mais avez un gros boost de confiance")
        print("Vous continuez ensuite votre chemin dans la forêt")
        res = 22
    elif choix == "2" :
        Gamestate["inventaire"]["fruit"] = 1
        print("Vous mettez le fruit dans votre sac")
        print("Vous continuez ensuite votre chemin dans la forêt")
        res =22
    else :
        res = 21
        
    
    return res

        