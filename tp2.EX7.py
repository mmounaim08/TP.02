nom1 = input("Nom de la première personne : ")
age1 = int(input("Âge de la première personne : "))

nom2 = input("Nom de la deuxième personne : ")
age2 = int(input("Âge de la deuxième personne : "))

nom3 = input("Nom de la troisième personne : ")
age3 = int(input("Âge de la troisième personne : "))

plus_agee = nom1
max_age = age1

if age2 > max_age:
    max_age = age2
    plus_agee = nom2

if age3 > max_age:
    max_age = age3
    plus_agee = nom3

print(f"La personne la plus âgée est {plus_agee} avec {max_age} ans.")
