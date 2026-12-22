

a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Infinité de solutions (identité évidente).")
        else:
            print("Aucune solution (équation impossible).")
    else:
        x = -c / b
        print(f"C'est une équation du 1er degré. Solution unique : x = {x}")
else:
    delta = b**2 - 4 * a * c
    print(f"Le discriminant (Delta) est : {delta}")
    
    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        print(f"Deux solutions distinctes : x1 = {x1} et x2 = {x2}")
    elif delta == 0:
        x0 = -b / (2 * a)
        print(f"Une solution double : x0 = {x0}")
    else:
        print("Aucune solution réelle (Delta négatif).")