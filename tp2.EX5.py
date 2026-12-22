note = float(input("Entrez une note numérique : "))

if 0 <= note <= 20:
    print("La note est valide et appartient à l'intervalle [0, 20].")
else:
    print("Erreur : La note doit être comprise entre 0 et 20.")