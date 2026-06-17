import random

ordinateur = random.randint(1, 100)
essais = 0
while True:
    utilisateur = int(input("Entrez un nombre entre 1 et 100 : "))
    essais += 1
    if utilisateur < ordinateur:
        print("C'est plus !")
    elif utilisateur > ordinateur:
        print("C'est moins !")
    else:
        print(f"Super ! Vous avez trouvé le nombre en {essais} essais.")
        break

   