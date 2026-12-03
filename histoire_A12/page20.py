def page20(gamestate: dict) -> int :
    res: int = -2
    
    print("Vous pénétrez alors dans la forêt que vous aviez aperçue. Du bleu dans les feuillages à quelques mètres de vous attire votre attention.")
    choix : str= input("Vous pouvez: 1- Vous en aprocher   2- Continuer votre chemin en vous en éloignant")
    if choix == "1":
        res= 21
    elif choix == "2":
        res = 22
        print("Vous continuez votre chemin")
    else :
        res = 20


    return res
        