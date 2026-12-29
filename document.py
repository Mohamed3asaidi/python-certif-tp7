from mixins import Horodatable, ValidationMixin, Serializable, Historisable


class Document(Horodatable, ValidationMixin, Serializable, Historisable):
    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def to_dict(self):
        return {"titre": self.titre, "contenu": self.contenu}

    def sauvegarder(self):
        self.valider()
        self.horodatage()
        self.enregistrer_etat(self.to_dict())
        print(f"Document '{self.titre}' sauvegardé.")
