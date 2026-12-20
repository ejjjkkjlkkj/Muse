"""Génère avec le mini-LLM entraîné de zéro (BPE + Transformer).

Exemples :
    python3 generer_llm.py --mode texte "le capitaine nemo"
    python3 generer_llm.py --mode code --langage rust "fn main() {"
    python3 generer_llm.py --mode code --langage python "def trier(liste):"
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from tokenizer_bpe import TokenizerBPE
from transformer import Transformer, _softmax

RACINE = Path(__file__).parent


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("debut", nargs="?", default="")
    parseur.add_argument("--mode", choices=("texte", "code"), default="texte")
    parseur.add_argument("--langage", default="python")
    parseur.add_argument("--longueur", type=int, default=160,
                         help="nombre de tokens à générer")
    parseur.add_argument("--temperature", type=float, default=0.7)
    parseur.add_argument("--vocabulaire", type=int, default=1536)
    args = parseur.parse_args()

    tokenizer = TokenizerBPE.charger(RACINE / f"tokenizer_{args.vocabulaire}.json")
    modele = Transformer.charger(RACINE / "llm.json")

    if args.mode == "texte":
        debut = "### texte\n" + args.debut
    else:
        debut = f"### code {args.langage}\n" + args.debut

    ids = tokenizer.encoder(debut)
    rng = np.random.default_rng()
    for _ in range(args.longueur):
        contexte = np.array([ids[-modele.contexte:]])
        logits, _ = modele._avant(contexte)
        probas = _softmax((logits[0, -1] / max(args.temperature, 1e-6))
                          .astype(np.float64))
        ids.append(int(rng.choice(len(probas), p=probas)))
    print(tokenizer.decoder(ids))


if __name__ == "__main__":
    main()
