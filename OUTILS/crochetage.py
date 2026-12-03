import random


def epreuve_crochetage():
    print(r"""
       .--------.
      / .------. \
     / /        \ \

     | |        | |
    _| |________| |_
  .' |_|        |_| '.
  '._____ ____ _____.'

  |     .'____'.     |
  '.__.'.'    '.'.__.'
  '.__  | COFFRE |  __.'

  |   '.'.____.'.'   |
  '.____'.____.'____.'
    """)
    print("🔐 ÉPREUVE : CROCHETAGE DU COFFRE")
    print(
        "Trouve le code secret à 3 chiffres différents (entre 1 et 6) en 5 essais max !\n"
    )

    # Génère un code secret de 3 chiffres uniques entre 1 et 6 (ex: "416")
    code_secret = "".join(random.sample("123456", 3))
    essais_restants = 5

    while essais_restants > 0:
        essai = input(
            f"Essai ({essais_restants} restant(s)) - Entre 3 chiffres (ex: 123) : "
        ).strip()

        # Vérification basique de la saisie
        if len(essai) != 3 or not essai.isdigit():
            print("⚠️  Entre exactement 3 chiffres !\n")
            continue

        # Victoire
        if essai == code_secret:
            print(r"""
       .--------.
      / .------. \
     / /        \ \

     | |        | |
    _| |________| |_   <-- CLIC !
  .' |_|        |_| '.
            """)
            print(f"🎉 BRAVO ! Le coffre s'ouvre ! Le code était bien {code_secret}.")
            return True

        # Génération des indices visuels pour chaque chiffre
        indices = []
        for i in range(3):
            if essai[i] == code_secret[i]:
                indices.append("[✓]")  # Bon chiffre, bonne place
            elif essai[i] in code_secret:
                indices.append("[~]")  # Bon chiffre, mauvaise place
            else:
                indices.append("[X]")  # Mauvais chiffre

        print(
            f"Résultat : {' '.join(indices)}   (✓ = Bien placé | ~ = Mal placé | X = Faux)\n"
        )
        essais_restants -= 1

    print(f"💥 TROP TARD ! La serrure se bloque. Le code était : {code_secret}")
    return False


# Lancement de l'épreuve
if __name__ == "__main__":
    epreuve_crochetage()
