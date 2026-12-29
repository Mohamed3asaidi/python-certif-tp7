from datetime import datetime
from mixins import ValidationMixin, Historisable, Journalisable


class Tache(ValidationMixin, Historisable, Journalisable):
    def __init__(self, titre, description):
        self.titre = titre
        self.valider()
        self.description = description
        self.date_creation = datetime.now()
        self.historique = []
        self.journaliser(f"Création de la tâche {titre}")

    def mettre_a_jour(self, description):
        self.valider()
        self.enregistrer_etat(self.description)
        self.description = description
        self.journaliser(f"Mise à jour de la tâche {self.titre}")

    def afficher_historique(self):
        for date, description in self.historique:
            print(f"{date}: {description}")
