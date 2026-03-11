# Realise Par:
# 1. NYIRENDA Amos
# 2. CHOUHE Jihane

from tabulate import tabulate  
from models import Personne, Etudiant, EtudiantGI
from utils import clear_screen, saisir_chaine, saisir_float, saisir_int
from stats import classer_etudiants, afficher_statistiques


etudiants = dict()



def ajouter_etudiant():
    print("\n── Ajouter un étudiant ──")
    nom     = saisir_chaine("Entrer le nom    : ")
    prenom  = saisir_chaine("Entrer le prénom : ")
    age     = saisir_int("Entrer l'âge     : ", min_val=1, max_val=120)
    filiere = saisir_chaine("Entrer la filière: ")
    niveau  = saisir_chaine("Entrer le niveau : ")

    print("Informations supplémentaires (ex: Email:a@b.com, Ville:Rabat) — laisser vide pour ignorer :")
    optionel = input("> ").strip()

    entries = {}
    if optionel:
        for opt in optionel.split(','):
            if ':' in opt:
                k, v = opt.split(':', 1)
                entries[k.strip()] = v.strip()

    etudiant = Etudiant(nom, prenom, age, filiere, niveau, **entries)

    new_id = max(etudiants.keys(), default=-1) + 1  
    etudiants[new_id] = etudiant
    print(f"\n  ✔ Étudiant ajouté avec l'ID {new_id}.\n")


def afficher_tous():
    print("\n── Liste des étudiants ──")

    if not etudiants:
        print("  ⚠ Aucun étudiant enregistré.")
        print("  Utilisez l'option 1 pour ajouter des étudiants.\n")
        return


    data = []
    for id_, stu in etudiants.items():
        data.append({
            "ID":       id_,
            "Nom":      stu.nom,
            "Prénom":   stu.prenom,
            "Âge":      stu.age,
            "Filière":  stu.filiere,
            "Niveau":   stu.niveau,
            "Moyenne":  f"{stu.avg():.2f}",
        })

    print("\n")
    print(tabulate(data, headers="keys", tablefmt="fancy_grid"))
    print("\n")


def ajouter_notes():
    print("\n── Ajouter des notes ──")
    et_id = saisir_int("Entrez l'ID de l'étudiant : ")
    etu   = etudiants.get(et_id)

    if etu is None:
        print("  ID invalide.\n")
        return

    n = saisir_int("Entrez le nombre de modules : ", min_val=1)
    for i in range(n):
        note = saisir_float(f"  Note module [{i + 1}] : ", min_val=0.0, max_val=20.0)
        etu.notes.append(note)

    print(f"\n  ✔ {n} note ajoutée. Moyenne actuelle : {etu.avg():.2f}\n")


def rechercher_etudiant():
    print("\n── Rechercher un étudiant ──")
    et_id = saisir_int("Entrez l'ID de l'étudiant : ")
    etu   = etudiants.get(et_id)

    if etu is None:
        print("   ID invalide.\n")
        return

    rows = [
        ["ID",       et_id],
        ["Nom",      etu.nom],
        ["Prénom",   etu.prenom],
        ["Âge",      etu.age],
        ["Filière",  etu.filiere],
        ["Niveau",   etu.niveau],
        ["Moyenne",  f"{etu.avg():.2f}"],
    ]

  
    extras = etu.others.get('others', {})
    for key, value in extras.items():
        rows.append([key.capitalize(), value])

    print("\n")
    print(tabulate(rows, headers=["Champ", "Valeur"], tablefmt="fancy_grid"))
    print("\n")


def supprimer_etudiant():
    print("\n── Supprimer un étudiant ──")
    et_id = saisir_int("Entrez l'ID de l'étudiant : ")
    etu   = etudiants.get(et_id)

    if etu is None:
        print("  ID invalide.\n")
        return

    confirm = input(f"  Confirmer la suppression de {etu.nom} {etu.prenom} ? (o/n) : ").strip().lower()
    if confirm == 'o':
        etudiants.pop(et_id)
        print(f"  Étudiant {etu.nom} {etu.prenom} supprimé.\n")
    else:
        print("  Suppression annulée.\n")


# ──────────────────────────────────────────────
#  MENU PRINCIPAL
# ──────────────────────────────────────────────

MENU = [
    ("1", "Ajouter un étudiant"),
    ("2", "Ajouter des notes"),
    ("3", "Afficher tous les étudiants"),
    ("4", "Rechercher un étudiant"),
    ("5", "Afficher les statistiques"),
    ("6", "Classer les étudiants par moyenne"),
    ("7", "Supprimer un étudiant"),
    ("8", "Quitter"),
    ("9", "Effacer l'écran"),
]


def start():
    while True:
        print("\n" + "=" * 40)
        print("      GESTION DES ÉTUDIANTS — ENSA")
        print("=" * 40)
        for code, label in MENU:
            print(f"  {code}. {label}")
        print("=" * 40)

        response = input(">>>> ").strip()

        if not response.isdigit():
            print("   Veuillez entrer un numéro valide.\n")
            continue

        match int(response):
            case 1: ajouter_etudiant()
            case 2: ajouter_notes()
            case 3: afficher_tous()
            case 4: rechercher_etudiant()
            case 5: afficher_statistiques(etudiants=etudiants)
            case 6: classer_etudiants(etudiants=etudiants)
            case 7: supprimer_etudiant()
            case 8:
                print("  Au revoir !\n")
                exit(0)
            case 9: clear_screen()
            case _: print("   Option invalide.\n")


if __name__ == '__main__':
    start()