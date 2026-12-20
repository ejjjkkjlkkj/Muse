"""Tokenizer BPE (byte-pair encoding) entraîné de zéro sur notre corpus.

C'est l'étape qui sépare un modèle caractère par caractère d'un LLM :
au lieu de prédire lettre par lettre, le modèle prédit des morceaux de
mots (« bon », « jour », « def », « return »...), appris en fusionnant
progressivement les paires de symboles les plus fréquentes du corpus.
Le même principe est utilisé par GPT et consorts, à plus grande échelle.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

MOTIF = re.compile(r"\s+|\w+|[^\w\s]", re.UNICODE)


class TokenizerBPE:
    def __init__(self, vocabulaire: list[str], fusions: list[tuple[str, str]]):
        self.vocabulaire = vocabulaire
        self.index = {t: i for i, t in enumerate(vocabulaire)}
        self.fusions = fusions
        self.rang = {paire: i for i, paire in enumerate(fusions)}

    # -- Entraînement -------------------------------------------------------
    @classmethod
    def entrainer(cls, texte: str, taille_vocabulaire: int = 2048,
                  afficher_toutes: int = 500) -> "TokenizerBPE":
        mots = Counter(MOTIF.findall(texte))
        # Chaque mot devient une liste de caractères.
        decoupages = {mot: list(mot) for mot in mots}
        vocabulaire = sorted({c for mot in mots for c in mot})
        fusions: list[tuple[str, str]] = []

        while len(vocabulaire) < taille_vocabulaire:
            paires: Counter = Counter()
            for mot, morceaux in decoupages.items():
                for a, b in zip(morceaux, morceaux[1:]):
                    paires[(a, b)] += mots[mot]
            if not paires:
                break
            meilleure = max(paires, key=paires.get)
            fusions.append(meilleure)
            vocabulaire.append(meilleure[0] + meilleure[1])
            for mot, morceaux in decoupages.items():
                nouveau, i = [], 0
                while i < len(morceaux):
                    if (i < len(morceaux) - 1
                            and (morceaux[i], morceaux[i + 1]) == meilleure):
                        nouveau.append(morceaux[i] + morceaux[i + 1])
                        i += 2
                    else:
                        nouveau.append(morceaux[i])
                        i += 1
                decoupages[mot] = nouveau
            if len(fusions) % afficher_toutes == 0:
                print(f"fusion {len(fusions)} : {meilleure} "
                      f"(vocabulaire {len(vocabulaire)})", flush=True)
        return cls(vocabulaire, fusions)

    # -- Encodage / décodage --------------------------------------------------
    def encoder(self, texte: str) -> list[int]:
        ids: list[int] = []
        inconnu = self.index.get(" ", 0)
        for mot in MOTIF.findall(texte):
            morceaux = list(mot)
            while len(morceaux) > 1:
                paires = [(self.rang.get((a, b), float("inf")), i)
                          for i, (a, b) in enumerate(zip(morceaux, morceaux[1:]))]
                rang, i = min(paires)
                if rang == float("inf"):
                    break
                morceaux[i:i + 2] = [morceaux[i] + morceaux[i + 1]]
            ids.extend(self.index.get(m, inconnu) for m in morceaux)
        return ids

    def decoder(self, ids: list[int]) -> str:
        return "".join(self.vocabulaire[i] for i in ids)

    # -- Sauvegarde -------------------------------------------------------------
    def sauvegarder(self, chemin: str | Path) -> None:
        Path(chemin).write_text(json.dumps(
            {"vocabulaire": self.vocabulaire,
             "fusions": [list(f) for f in self.fusions]},
            ensure_ascii=False), encoding="utf-8")

    @classmethod
    def charger(cls, chemin: str | Path) -> "TokenizerBPE":
        donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
        return cls(donnees["vocabulaire"],
                   [tuple(f) for f in donnees["fusions"]])
