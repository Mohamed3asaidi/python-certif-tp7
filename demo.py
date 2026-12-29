from document import Document
from contrat import Contrat
from tache import Tache

if __name__ == '__main__':
    Document('Rapport', 'Contenu important').sauvegarder()
    contrat = Contrat(1, 'Initial')
    contrat.modifier('Révisé')
    print(contrat.to_json())
    tache = Tache('Préparer le TP', 'Lire le cours')
    tache.mettre_a_jour('Écrire les tests')
    tache.afficher_historique()
