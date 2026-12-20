"""Entraîne le modèle de zéro sur data/corpus.txt et sauvegarde modele.json."""

import argparse
from pathlib import Path

from modele import ModeleLangage, vocabulaire_depuis

RACINE = Path(__file__).parent


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("--etapes", type=int, default=3000)
    parseur.add_argument("--corpus", type=Path, default=RACINE / "data" / "corpus.txt")
    parseur.add_argument("--sortie", type=Path, default=RACINE / "modele.json")
    args = parseur.parse_args()

    texte = args.corpus.read_text(encoding="utf-8")
    modele = ModeleLangage(vocabulaire_depuis(texte))
    x, y = modele.exemples(texte)
    print(f"corpus : {len(texte)} caractères, vocabulaire : {len(modele.vocabulaire)}")
    print(f"perte avant entraînement : {modele.perte(x, y):.4f}")

    modele.entrainer(texte, etapes=args.etapes)

    print(f"perte après entraînement : {modele.perte(x, y):.4f}")
    modele.sauvegarder(args.sortie)
    print(f"modèle sauvegardé dans {args.sortie}")
    print("\nexemple de génération :")
    print(modele.generer("bonjour", longueur=200, graine=1))


if __name__ == "__main__":
    main()
