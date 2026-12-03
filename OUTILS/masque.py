def masque(gameState: dict):
    if gameState["inventaire"]["masque"]["durabilité"] <= 0:
        gameState["vie"] -= 10
        if gameState["vie"] <= 0:
            res = -1
    else:
        gameState["inventaire"]["masque"]["durabilité"] -= 5
    print("\nIl reste" , gameState["inventaire"]["masque"]["durabilité"], "durabilité à votre masque.")
