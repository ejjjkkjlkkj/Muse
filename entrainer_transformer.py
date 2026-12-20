"""Entraîne le Transformer de zéro sur le corpus complet texte + code.

10 % des blocs sont mis de côté pour la validation, mesurée séparément
sur le texte et sur le code : le modèle ne les voit jamais pendant
l'entraînement. Le modèle est sauvegardé régulièrement pendant
l'entraînement (point de reprise) puis à la fin dans transformer.json.
"""

import argparse
import random
import re
from pathlib import Path

import numpy as np

from transformer import Transformer

RACINE = Path(__file__).parent


def separer(corpus: str):
    blocs = re.split(r"(?=### (?:texte|code)\n)", corpus)
    blocs = [b for b in blocs if b.strip()]
    random.Random(7).shuffle(blocs)
    coupure = int(len(blocs) * 0.9)
    entrainement = "\n".join(blocs[:coupure])
    validation = blocs[coupure:]
    val_texte = "\n".join(b for b in validation if b.startswith("### texte"))
    val_code = "\n".join(b for b in validation if b.startswith("### code"))
    return entrainement, val_texte, val_code


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("--etapes", type=int, default=1800)
    parseur.add_argument("--corpus", type=Path,
                         default=RACINE / "data" / "corpus_complet.txt")
    parseur.add_argument("--sortie", type=Path, default=RACINE / "transformer.json")
    args = parseur.parse_args()

    corpus = args.corpus.read_text(encoding="utf-8")
    texte_entrainement, val_texte, val_code = separer(corpus)
    vocabulaire = sorted(set(corpus))
    modele = Transformer(vocabulaire)
    ids = np.array(modele.encoder(texte_entrainement))
    ids_texte = np.array(modele.encoder(val_texte))
    ids_code = np.array(modele.encoder(val_code))

    print(f"corpus : {len(corpus)} caractères, vocabulaire : {len(vocabulaire)}",
          flush=True)
    print(f"paramètres : {modele.nombre_parametres()}", flush=True)
    print(f"validation texte avant : {modele.evaluer(ids_texte):.4f}", flush=True)
    print(f"validation code  avant : {modele.evaluer(ids_code):.4f}", flush=True)

    def point_de_reprise(m, etape):
        m.sauvegarder(args.sortie)
        print(f"  modèle sauvegardé à l'étape {etape}", flush=True)

    modele.entrainer(ids, etapes=args.etapes, taille_lot=64,
                     afficher_toutes=100, rappel=point_de_reprise)

    print(f"validation texte après : {modele.evaluer(ids_texte):.4f}")
    print(f"validation code  après : {modele.evaluer(ids_code):.4f}")
    modele.sauvegarder(args.sortie)
    print(f"modèle sauvegardé dans {args.sortie}")
    for debut in ("### texte\nle capitaine nemo", "### texte\ndans la cathédrale",
                  "### code\ndef ", "### code\nclass "):
        print(f"\n--- génération à partir de {debut!r} ---")
        print(modele.generer(debut, longueur=250, temperature=0.7, graine=1))


if __name__ == "__main__":
    main()
