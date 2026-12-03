import time
from OUTILS.masque import masque
def page55(gameState: dict) -> int:     #vallée 2
    res: int = -2

    print("\nVous attaquez donc le tigre.")
    time.sleep(1)
    
    if gameState["inventaire"]["armure"]["id"] == "armure du combattant":
        print("\nLe combat était acharné, vous vous y êtes dédié corps et âme.")
        time.sleep(2)
        print("\nVoys avez éliminer la cible.")
        res = 100
    elif gameState["inventaire"]["armure"]["id"] == "armure éclaireur":
        print("\nLe tigre était trop fort pour vous, vous avez échoué.")
        time.sleep(1)
        res = -1
    else:
        res = 55
    masque(gameState)
    return res