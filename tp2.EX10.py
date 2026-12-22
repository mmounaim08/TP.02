lettre = input("Entrez une lettre de l'alphabet : ").lower()

if len(lettre) == 1 and 'a' <= lettre <= 'z':
    if lettre in ['a', 'e', 'i', 'o', 'u', 'y']:
        print("Il s'agit d'une voyelle.")
    else:
        print("Il s'agit d'une consonne.")
else:
    print("Veuillez saisir une seule lettre valide.")