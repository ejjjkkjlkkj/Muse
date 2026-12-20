"""Génère du texte avec le modèle entraîné (modele.json)."""

import argparse
from pathlib import Path

from modele import ModeleLangage

RACINE = Path(__file__).parent


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("debut", nargs="?", default="bonjour")
    parseur.add_argument("--longueur", type=int, default=200)
    parseur.add_argument("--temperature", type=float, default=0.8)
    parseur.add_argument("--modele", type=Path, default=RACINE / "modele.json")
    args = parseur.parse_args()

    if not args.modele.exists():
        raise SystemExit("modele.json introuvable : lance d'abord `python3 entrainer.py`.")
    modele = ModeleLangage.charger(args.modele)
    print(modele.generer(args.debut, longueur=args.longueur,
                         temperature=args.temperature))


if __name__ == "__main__":
    main()
