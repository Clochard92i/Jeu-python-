def page23(gamestate: dict) -> int :
    res: int = -2
    
    print("Vous vous retrouver dans ce réseau de tunnel plongé dans la pénombre.")
    print("En mettant votre main devant vous vous comprenez que deux tunnels partent de là où vous vous trouvez.")
    choix : str = input("Vous pouvez 1- prendre le tunnel qui continue tout droit      2- prendre le tunnel qui tourne à gauche")
    if choix == "1" :
        res = 24
    elif choix =="2":
        res = 28
    else:
        res = 23
    return res
