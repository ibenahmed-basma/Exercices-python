contacts = []

while True:
    print("\n1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        nom = input("Nom du contact : ")
        contacts.append(nom)
        print("Contact ajouté.")

    elif choix == "2":
        if not contacts:
            print("Aucun contact.")
        else:
            for i, contact in enumerate(contacts, 1):
                print(i, "-", contact)

    elif choix == "3":
        print("Programme terminé.")
        break

    else:
        print("Choix invalide.")