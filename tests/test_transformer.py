import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

from transformer import Transformer


def petit_modele():
    return Transformer(list("abcde "), contexte=6, dimension=8,
                       tetes=2, couches=2, dtype=np.float64)


def test_gradient_numerique():
    rng = np.random.default_rng(0)
    modele = petit_modele()
    x = rng.integers(0, 6, size=(2, 6))
    y = rng.integers(0, 6, size=(2, 6))
    _, gradients = modele.perte_et_gradients(x, y)
    eps = 1e-6
    for nom in ("embedding", "couche0_Wq", "couche0_W1", "sortie_W"):
        parametre = modele.parametres[nom]
        index = tuple(rng.integers(0, s) for s in parametre.shape)
        original = parametre[index]
        parametre[index] = original + eps
        perte_plus, _ = modele.perte_et_gradients(x, y)
        parametre[index] = original - eps
        perte_moins, _ = modele.perte_et_gradients(x, y)
        parametre[index] = original
        numerique = (perte_plus - perte_moins) / (2 * eps)
        assert abs(numerique - gradients[nom][index]) < 1e-5


def test_attention_causale():
    modele = petit_modele()
    x = np.array([[0, 1, 2, 3, 4, 5]])
    x2 = x.copy()
    x2[0, -1] = 0
    logits1, _ = modele._avant(x)
    logits2, _ = modele._avant(x2)
    # Changer le dernier caractère ne doit rien changer avant lui.
    assert np.allclose(logits1[:, :-1], logits2[:, :-1], atol=1e-9)


def test_entrainement_et_generation(tmp_path):
    texte = "### texte\nbonjour le monde. " * 40 + "### code\ndef f(x):\n    return x\n" * 40
    modele = Transformer(sorted(set(texte)), contexte=16, dimension=32,
                         tetes=4, couches=2)
    ids = np.array(modele.encoder(texte))
    avant = modele.evaluer(ids)
    modele.entrainer(ids, etapes=60, taille_lot=16, afficher_toutes=10_000)
    assert modele.evaluer(ids) < avant
    sortie = modele.generer("### code\ndef ", longueur=30, graine=0)
    assert len(sortie) == len("### code\ndef ") + 30
    chemin = tmp_path / "transformer.json"
    modele.sauvegarder(chemin)
    recharge = Transformer.charger(chemin)
    assert recharge.generer("### texte\nbonjour", longueur=20, graine=1) == \
        modele.generer("### texte\nbonjour", longueur=20, graine=1)
