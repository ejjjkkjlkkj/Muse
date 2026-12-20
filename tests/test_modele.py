import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from modele import ModeleLangage, vocabulaire_depuis

TEXTE = "bonjour le monde. bonjour le soleil. bonjour la lune. " * 10


def test_la_perte_diminue():
    modele = ModeleLangage(vocabulaire_depuis(TEXTE))
    x, y = modele.exemples(TEXTE)
    avant = modele.perte(x, y)
    modele.entrainer(TEXTE, etapes=300, afficher_toutes=10_000)
    assert modele.perte(x, y) < avant


def test_generation_longueur():
    modele = ModeleLangage(vocabulaire_depuis(TEXTE))
    sortie = modele.generer("bonjour", longueur=50, graine=0)
    assert len(sortie) == len("bonjour") + 50


def test_sauvegarde_et_chargement(tmp_path):
    modele = ModeleLangage(vocabulaire_depuis(TEXTE))
    chemin = tmp_path / "modele.json"
    modele.sauvegarder(chemin)
    recharge = ModeleLangage.charger(chemin)
    assert recharge.vocabulaire == modele.vocabulaire
    assert recharge.generer("bonjour", longueur=20, graine=3) == \
        modele.generer("bonjour", longueur=20, graine=3)
