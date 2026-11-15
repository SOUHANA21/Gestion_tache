
# Application Python de gestion des tâches

taches = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1 - Ajouter une tâche")
    print("2 - Afficher les tâches")
    print("3 - Rechercher une tâche")
    print("0 - Quitter")

    choix = input("Votre choix : ")

    # 1 - Ajouter une tâche
    if choix == "1":
        titre = input("Titre de la tâche : ")

        if titre.strip() == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches.append(titre)
            print("Tâche ajoutée avec succès.")

    # 2 - Afficher les tâches
    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\n=== MES TÂCHES ===")

            for i in range(len(taches)):
                print(i + 1, "-", taches[i])

    # 3 - Rechercher une tâche
    elif choix == "3":
        mot_cle = input("Mot-clé à rechercher : ")
        trouve = False

        for i in range(len(taches)):
            if mot_cle.lower() in taches[i].lower():
                print(i + 1, "-", taches[i])
                trouve = True

        if trouve == False:
            print("Aucune tâche correspondante.")

    # 0 - Quitter
    elif choix == "0":
        print("Au revoir !")
        break

    # Choix invalide
    else:
        print("Choix invalide. Veuillez réessayer.")
