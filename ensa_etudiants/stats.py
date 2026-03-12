from tabulate import tabulate


def classer_etudiants(etudiants: dict):

    if not etudiants:
        print("\n  Aucun etudiant enregistre\n")
        return

    etus = [etu for _, etu in etudiants.items()]
    etus_sorted = sorted(etus, key=lambda etu: -etu.avg())

    data = []
    for rank, etu in enumerate(etus_sorted, start=1):
        data.append({
            "Rang":     rank,
            "Nom":      etu.nom,
            "Prenom":   etu.prenom,
            "Filiere":  etu.filiere,
            "Niveau":   etu.niveau,
            "Moyenne":  f"{etu.avg():.2f}",
        })

    print("\n")
    print(tabulate(data, headers="keys", tablefmt="fancy_grid"))
    print("\n")


def afficher_statistiques(etudiants: dict):

    if not etudiants:
        print("\n   Aucun etudiant enregistre\n")
        return

    averages = [etu.avg() for _, etu in etudiants.items()]
    moyenne_generale = sum(averages) / len(averages)
    meilleure_moyenne = max(averages)
    pire_moyenne = min(averages)

    meilleur = max(etudiants.values(), key=lambda e: e.avg())
    moins_bon = min(etudiants.values(), key=lambda e: e.avg())

    stats = [
        ["Nombre d etudiants",  len(etudiants)],
        ["Moyenne generale",    f"{moyenne_generale:.2f}"],
        ["Meilleure moyenne",   f"{meilleure_moyenne:.2f}  ({meilleur.nom} {meilleur.prenom})"],
        ["Pire moyenne",        f"{pire_moyenne:.2f}  ({moins_bon.nom} {moins_bon.prenom})"],
    ]

    print("\n")
    print(tabulate(stats, headers=["Statistique", "Valeur"], tablefmt="fancy_grid"))
    print("\n")