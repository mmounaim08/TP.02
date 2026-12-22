a = int(input("Entrez l'entier strictement positif A : "))
b = int(input("Entrez l'entier strictement positif B : "))

if b > 0 and a > 0:
    if a % b == 0:
        print(f"A ({a}) est divisible par B ({b}).")
    else:
        print(f"A ({a}) n'est pas divisible par B ({b}).")
else:
    print("Veuillez saisir des entiers strictement positifs.")