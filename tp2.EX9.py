caractere = input("Entrez un caractère : ")

if len(caractere) == 1:
    if 'A' <= caractere <= 'Z':
        print("Il s'agit d'une lettre majuscule.")
    elif 'a' <= caractere <= 'z':
        print("Il s'agit d'une lettre minuscule.")
    else:
        print("Autre caractère")
else:
    print("Veuillez saisir un seul caractère.")