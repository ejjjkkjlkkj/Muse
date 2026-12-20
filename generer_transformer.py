"""Génère du texte ou du code avec le Transformer entraîné.

Exemples :
    python3 generer_transformer.py --mode texte "le capitaine nemo"
    python3 generer_transformer.py --mode code "def trier(liste):"
"""

import argparse
from pathlib import Path

from transformer import Transformer

RACINE = Path(__file__).parent


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("debut", nargs="?", default="")
    parseur.add_argument("--mode", choices=("texte", "code"), default="texte")
    parseur.add_argument("--longueur", type=int, default=300)
    parseur.add_argument("--temperature", type=float, default=0.7)
    parseur.add_argument("--modele", type=Path, default=RACINE / "transformer.json")
    args = parseur.parse_args()

    if not args.modele.exists():
        raise SystemExit("transformer.json introuvable : lance d'abord "
                         "`python3 entrainer_transformer.py`.")
    modele = Transformer.charger(args.modele)
    debut = f"### {args.mode}\n" + args.debut
    print(modele.generer(debut, longueur=args.longueur,
                         temperature=args.temperature))


if __name__ == "__main__":
    main()
