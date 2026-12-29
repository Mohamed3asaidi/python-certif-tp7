import json
import tempfile
import unittest
from pathlib import Path

from contrat import Contrat
from document import Document
from mixins import Validable
from tache import Tache


class TestMixins(unittest.TestCase):
    def test_document(self):
        doc = Document('Rapport', 'Texte')
        doc.sauvegarder()
        self.assertEqual(Document.from_json(doc.to_json()).titre, 'Rapport')
        with self.assertRaises(ValueError):
            Document(' ', 'Texte')
        with self.assertRaises(TypeError):
            Validable()

    def test_contrat(self):
        contrat = Contrat(1, 'Initial')
        contrat.modifier('Révisé')
        self.assertEqual(json.loads(contrat.to_json()), {'id': 1, 'description': 'Révisé'})
        self.assertEqual(contrat.historique[0][1]['description'], 'Initial')
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / 'contrat.csv'
            contrat.exporter_csv(chemin)
            self.assertIn('Révisé', chemin.read_text(encoding='utf-8'))

    def test_tache(self):
        with self.assertRaises(ValueError):
            Tache('', 'Texte')
        tache = Tache('Rapport', 'Version 1')
        tache.mettre_a_jour('Version 2')
        tache.mettre_a_jour('Version 3')
        self.assertEqual([etat for _, etat in tache.historique], ['Version 1', 'Version 2'])
        self.assertEqual(tache.description, 'Version 3')
        with self.assertRaises(ValueError):
            tache.titre = ' '


if __name__ == '__main__':
    unittest.main()
