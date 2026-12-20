"""Entraîne le modèle de zéro sur le corpus littéraire et sauvegarde modele.json.

10 % des lignes du corpus sont mises de côté comme validation : le modèle
ne les voit jamais pendant l'entraînement, ce qui permet de mesurer s'il
généralise au lieu de simplement mémoriser.
"""

import argparse
import random
from pathlib import Path

from modele import ModeleLangage, vocabulaire_depuis

RACINE = Path(__file__).parent


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("--etapes", type=int, default=12000)
    parseur.add_argument("--corpus", type=Path, default=RACINE / "data" / "corpus_litterature.txt")
    parseur.add_argument("--sortie", type=Path, default=RACINE / "modele.json")
    args = parseur.parse_args()

    texte = args.corpus.read_text(encoding="utf-8")
    lignes = [ligne for ligne in texte.splitlines() if ligne.strip()]
    random.Random(7).shuffle(lignes)
    coupure = int(len(lignes) * 0.9)
    texte_entrainement = "\n".join(lignes[:coupure])
    texte_validation = "\n".join(lignes[coupure:])

    modele = ModeleLangage(vocabulaire_depuis(texte))
    parametres = sum(p.size for p in modele.parametres.values())
    x_val, y_val = modele.exemples(texte_validation)
    print(f"corpus : {len(texte)} caractères, vocabulaire : {len(modele.vocabulaire)}")
    print(f"paramètres : {parametres}")
    print(f"perte de validation avant entraînement : {modele.perte(x_val, y_val):.4f}")

    modele.entrainer(texte_entrainement, etapes=args.etapes,
                     afficher_toutes=1000)

    print(f"perte de validation après entraînement : {modele.perte(x_val, y_val):.4f}")
    modele.sauvegarder(args.sortie)
    print(f"modèle sauvegardé dans {args.sortie}")
    for debut in ("paris", "le capitaine", "la mer"):
        print(f"\nexemple de génération à partir de « {debut} » :")
        print(modele.generer(debut, longueur=180, temperature=0.8, graine=1))


if __name__ == "__main__":
    main()
