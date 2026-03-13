class Employe:

    def __init__(self, numeroPers, nom, prenom):
        self.numeroPers = numeroPers
        self.nom = nom
        self.prenom = prenom
        self.voitureService = None

    def afficherInformations(self):
        print("Employé :", self.numeroPers, self.nom, self.prenom)

        if self.voitureService:
            print("Voiture de service :")
            self.voitureService.afficherInformations()
        else:
            print("Aucune voiture assignée")

    def affecterVoiture(self, voiture):

        if self.voitureService is not None:
            print("Cet employé possède déjà une voiture.")
            return

        if voiture.chauffeur is not None:
            print("Cette voiture est déjà assignée à un autre employé.")
            return

        self.voitureService = voiture
        voiture.chauffeur = self

    def retirerVoiture(self):

        if self.voitureService is None:
            print("Cet employé n'a pas de voiture.")
            return

        self.voitureService.chauffeur = None
        self.voitureService = None

class Voiture:

    def __init__(self, matricule, annee, marque, kilometrage):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = None

    def afficherInformations(self):
        print("Voiture :", self.matricule, self.marque, self.annee)
        print("Kilométrage :", self.kilometrage)

        if self.chauffeur:
            print("Assignée à :", self.chauffeur.nom, self.chauffeur.prenom)
        else:
            print("Aucun employé assigné")

emp1 = Employe("E01", "Ali", "Boukhalfa")
emp2 = Employe("E02", "zizou", "lite")

v1 = Voiture("AA123", 2020, "Toyota", 50000)
v2 = Voiture("BB456", 2019, "Honda", 65000)
v3 = Voiture("CC789", 2021, "BMW", 30000)

emp1.afficherInformations()
emp2.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
v3.afficherInformations()

emp1.affecterVoiture(v1)
emp2.affecterVoiture(v2)

print("Après assignation :")

emp1.afficherInformations()
emp2.afficherInformations()

emp1.retirerVoiture()

print("Après retrait :")

emp1.afficherInformations()
v1.afficherInformations()

emp1.affecterVoiture(v2)

