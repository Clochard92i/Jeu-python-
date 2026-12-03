from OUTILS.masque import masque
def page107(gameState: dict) -> int:    
    res: int = -2
    print("En vous approchant de la lueur vous vous rendez compte qu'il s'agit d'un campement avec un feu et des tentes en os et en peaux")
    print("Vous pouvez   1- vous approcher du campement      2- rester discret ")
    choix2 : str = input(">")
    if choix2 == "1" :
        res = 101
    elif choix2 == "2":
        res = 103
    else :
        res = 107
    masque(gameState)
    return res