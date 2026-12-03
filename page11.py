import time
from OUTILS.masque import masque

def page11(gameState: dict) -> int:     #chemin
    res: int = -2
    carte = r"""
╔══════════════════════════════════════════════════════════════════════╗
║                        CARTE DES TERRES INCONNUES                    ║
╚══════════════════════════════════════════════════════════════════════╝

        /\                                                 &&& &&
       /  \    /\                                        &&\/&\|&@&&
      /    \  /  \          ~~~~~~~~~~~~~~~              &_--()&\|&~
     /______\/____\         ~  LA VALLÉE  ~                 _|||_
    [2] LES MONTAGNES       ~~~~~~~~~~~~~~~             [1] LA FORÊT
     (Chemin périlleux)       [3] (Plaines)             (Sentier obscur)
            \                      |                      /
             \                     |                     /
              \                    |                    /
               \                   |                   /
                +------------------+------------------+
                                   |
                                   v
                           +---------------+
                           | Vous êtes ici |
                           |  Croisée des  |
                           |    chemins    |
                           +---------------+


"""
    print("\nVous vous engagez sur un chemin surement construit pendant l'ère Cénozoïque.")
    time.sleep(2)
    print(carte)
    time.sleep(3)
    print("\nTrois chemins s'offrent à vous : ")
    print("\n1 - Forêt sombre   2 - Montagne enneigée   3 - Vallée")
    
    choix: str = input("> ")
    
    if choix == "1":
        res = 20
    elif choix == "2":
        res = 12
    elif choix == "3":
        res = 50
    else:
        print("Choix invalide")
        res = 11
    
    
    masque(gameState)
    return res

