import time
def qte(difficulté):
    liste :list = []
    deltat=0
    print("appuie le plus vite possible sur entrée")
    print("3")
    time.sleep(0.2)
    print("2")
    time.sleep(0.2)
    print("1")
    time.sleep(0.2)
    début = time.perf_counter()
    time.sleep(1)
    while deltat < 3:
        deltat = time.perf_counter() - début
        liste.append("1"+str(input("")))
    if len(liste)>= difficulté :
        print("Bravo vous avez réussi !")
        return True
    else :
        print("Vous n'avez pas réussi...")
        return False
    
    