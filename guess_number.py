import random  

utilisateur = int(input("Entrez un nombre entre 1 et 100: "))
ordinateur = random.randint(1, 101)

if utilisateur < ordinateur:
    print("Le nombre que vous avez choisi est inférieur au nombre choisi par l'ordinateur.")

elif utilisateur > ordinateur:
    print("Le nombre que vous avez choisi est supérieur au nombre choisi par l'ordinateur.")

else:
    print("Félicitations! Vous avez deviné le nombre choisi par l'ordinateur.")