from abc import ABC, abstractmethod
from copy import deepcopy
from datetime import datetime
import csv
import json


class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable(ABC):
    @abstractmethod
    def valider(self):
        pass


class ValidationMixin(Validable):
    @property
    def titre(self):
        return self._titre

    @titre.setter
    def titre(self, valeur):
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Titre manquant.")
        self._titre = valeur

    def valider(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Titre manquant.")


class Serializable:
    def to_dict(self):
        return {k: v for k, v in vars(self).items() if not k.startswith('_')}

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, contenu):
        return cls(**json.loads(contenu))


class Historisable:
    def enregistrer_etat(self, etat):
        if not hasattr(self, 'historique'):
            self.historique = []
        self.historique.append((datetime.now(), deepcopy(etat)))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class ExportCSVMixin:
    def exporter_csv(self, chemin):
        donnees = self.to_dict()
        with open(chemin, 'w', encoding='utf-8', newline='') as fichier:
            writer = csv.DictWriter(fichier, fieldnames=list(donnees))
            writer.writeheader()
            writer.writerow(donnees)
