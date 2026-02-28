n1 = float(input("Premier nombre : "))
n2 = float(input("Deuxième nombre : "))

print("1: Addition")
print("2: Soustraction")
print("3: Multiplication")
print("4: Division")

choix = input("Choix : ")

if choix == "1":
    print("Résultat :", n1 + n2)
elif choix == "2":
    print("Résultat :", n1 - n2)
elif choix == "3":
    print("Résultat :", n1 * n2)
elif choix == "4":
    if n2 != 0:
        print("Résultat :", n1 / n2)
    else:
        print("Division par zéro impossible.")
else:
    print("Choix invalide.")