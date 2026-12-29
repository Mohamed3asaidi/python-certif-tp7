from mixins import Serializable, Historisable, Journalisable, ExportCSVMixin


class Contrat(Serializable, Historisable, Journalisable, ExportCSVMixin):
    def __init__(self, id, description):
        self.id = id
        self.description = description
        self.historique = []

    def to_dict(self):
        return {"id": self.id, "description": self.description}

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat(self.to_dict())
        self.description = nouvelle_desc
