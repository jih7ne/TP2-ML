class Personne:
    def __init__(self, nom, prenom, age, **others):
        self.age = age
        self.nom = nom
        self.prenom = prenom
        self.others = others  # stored as {'others': {...}}


class Etudiant(Personne):
    def __init__(self, nom, prenom, age, filiere, niveau, **others):
        super().__init__(nom, prenom, age, others=others)
        self.filiere = filiere
        self.niveau = niveau
        self.notes = list()

    def avg(self):
        if len(self.notes) == 0:
            return 0.0
        return sum(self.notes) / len(self.notes)

    def __str__(self):
        return (f"Etudiant(nom={self.nom}, prenom={self.prenom}, "
                f"age={self.age}, filiere={self.filiere}, "
                f"niveau={self.niveau}, moyenne={self.avg():.2f})")


class EtudiantGI(Etudiant):
    def __init__(self, nom, prenom, age, filiere, niveau, *notes, **others):
        super().__init__(nom, prenom, age, filiere, niveau, **others)
        self.notes = list(notes)