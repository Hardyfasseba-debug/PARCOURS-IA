import random  

ordinateur = random.randint(1, 100)
while True:
    utilisateur = int(input("Entrez un nombre entre 1 et 100: "))
    if utilisateur < ordinateur:
        print("C'est plus !")

    elif utilisateur > ordinateur:
        print("C'est moins !")

    else:
        print("Bravo ! Vous avez trouvé le nombre.")
        break
    