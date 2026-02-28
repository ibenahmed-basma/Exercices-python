age = int(input("Saisir votre âge : "))

if 0 <= age <= 12:
    print("Vous êtes un Enfant.")
elif 13 <= age <= 17:
    print("Vous êtes un Adolescent.")
elif 18 <= age <= 64:
    print("Vous êtes un Adulte.")
elif age >= 65:
    print("Vous êtes un Senior.")
else:
    print("Âge invalide.")