import random
import time
"""
1.générale flop
2.générale médium
3.générale réussi
4.choix flop
5.Choix médium
6.choix réussi
9.phrase de fin victoire
8.phrase de fin nul
7.phrase de fin défaite
"""
def combat():
    affichage = []
    choix : str = input("> ")
    combat_phrases = {
    "Le coup frappe l'adversaire de plein fouet.": 6,
    "L'esquive est parfaite, l'ennemi rate son attaque.": 6,
    "Votre lame fend l'air et touche sa cible.": 3,
    "Un coup critique renverse totalement la situation !": 3,
    "L'adversaire est étourdi par votre riposte.": 6,
    "La frappe transperce la défense ennemie.": 6,
    "L'adversaire tombe et ne peut se relever, ce qui met fin au duel.": 3,
    "L'ennemi recule sous une pluie de coups.": 3,
    "Le choc projette l'adversaire au sol.": 6,
    "Victoire éclatante au terme d'un échange intense.": 9,

    "Les deux combattants échangent des coups sans vainqueur.": 2,
    "L'attaque est parée de justesse par le bouclier.": 5,
    "Le duel s'éternise sans avantage décisif.": 2,
    "Un coup manqué de peu par les deux camps.": 2,
    "La tension monte mais personne ne cède.": 2,
    "L'esquive vous sauve la mise in extremis.": 5,
    "Un corps à corps serré qui ne donne rien.": 2,
    "Les gardes restent impénétrables.": 2,
    "L'échange de coups se solde par un statu quo.": 2,
    "Personne ne parvient à prendre l'ascendant.": 8,

    "Votre parade arrive trop tard, vous encaissez le coup.": 4,
    "L'adversaire vous désarme d'un geste sec.": 1,
    "Le coup ennemi vous projette en arrière.": 1,
    "Une erreur d'inattention vous coûte cher.": 4,
    "Vous trébuchez et subissez l'assaut.": 1,
    "La défense cède sous la pression ennemie.": 1,
    "Un coup violent vous sonne sur le champ.": 1,
    "L'ennemi prend l'avantage avec une feinte.": 4,
    "Vous encaissez une lourde attaque de plein fouet.": 4,
    "C'est la défaite, vous devez vous incliner.": 7
    }
    if choix == "1":    #Win
        for l in range(1, random.randint(3,4)):
            affichage.append(combat_phrase[3] = random.choice(list(combat_phrases.keys())))
    elif choix == "2":   #Medium
        
        
    elif choix == "3":   #Lose
        
        
        
    for i in range(1, len(affichage)):
        print()
        time.sleep(1)
        
        






combat()