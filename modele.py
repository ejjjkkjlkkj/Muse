"""Un petit modèle de langage entraîné de zéro.

Aucun modèle pré-entraîné, aucun framework d'apprentissage automatique :
les embeddings, la propagation avant, la rétropropagation, la perte
d'entropie croisée et l'optimiseur Adam sont écrits ici, à la main.
NumPy ne sert qu'au calcul matriciel.

Architecture (modèle de langage neuronal à contexte fixe) :
    caractères du contexte -> embeddings -> couche cachée (tanh)
    -> logits -> softmax -> caractère suivant
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


class ModeleLangage:
    def __init__(
        self,
        vocabulaire: list[str],
        contexte: int = 16,
        dimension_embedding: int = 24,
        dimension_cachee: int = 128,
        graine: int = 42,
    ) -> None:
        self.vocabulaire = vocabulaire
        self.index = {c: i for i, c in enumerate(vocabulaire)}
        self.contexte = contexte
        self.dimension_embedding = dimension_embedding
        self.dimension_cachee = dimension_cachee

        rng = np.random.default_rng(graine)
        v = len(vocabulaire)
        d = dimension_embedding
        h = dimension_cachee
        # Initialisation aléatoire : le modèle ne sait rien au départ.
        self.parametres = {
            "embedding": rng.normal(0, 0.1, size=(v, d)),
            "W1": rng.normal(0, math.sqrt(1 / (contexte * d)), size=(contexte * d, h)),
            "b1": np.zeros(h),
            "W2": rng.normal(0, math.sqrt(1 / h), size=(h, v)),
            "b2": np.zeros(v),
        }
        # État de l'optimiseur Adam, lui aussi implémenté à la main.
        self._m = {k: np.zeros_like(p) for k, p in self.parametres.items()}
        self._v = {k: np.zeros_like(p) for k, p in self.parametres.items()}
        self._etape_adam = 0

    # -- Encodage ---------------------------------------------------------
    def encoder(self, texte: str) -> list[int]:
        espace = self.index.get(" ", 0)
        return [self.index.get(c, espace) for c in texte.lower()]

    def exemples(self, texte: str) -> tuple[np.ndarray, np.ndarray]:
        """Transforme un texte en paires (contexte, caractère suivant)."""
        ids = self.encoder(texte)
        x, y = [], []
        for i in range(len(ids) - self.contexte):
            x.append(ids[i : i + self.contexte])
            y.append(ids[i + self.contexte])
        return np.array(x), np.array(y)

    # -- Propagation avant -------------------------------------------------
    def _avant(self, x: np.ndarray):
        p = self.parametres
        emb = p["embedding"][x]                       # (lot, contexte, d)
        plat = emb.reshape(len(x), -1)                # (lot, contexte*d)
        cache = np.tanh(plat @ p["W1"] + p["b1"])     # (lot, h)
        logits = cache @ p["W2"] + p["b2"]            # (lot, vocabulaire)
        return emb, plat, cache, logits

    @staticmethod
    def _softmax(logits: np.ndarray) -> np.ndarray:
        stable = logits - logits.max(axis=1, keepdims=True)
        exp = np.exp(stable)
        return exp / exp.sum(axis=1, keepdims=True)

    def perte(self, x: np.ndarray, y: np.ndarray) -> float:
        _, _, _, logits = self._avant(x)
        probas = self._softmax(logits)
        return float(-np.log(probas[np.arange(len(y)), y] + 1e-12).mean())

    # -- Rétropropagation + Adam -------------------------------------------
    def _un_pas(self, x: np.ndarray, y: np.ndarray, taux: float) -> float:
        p = self.parametres
        lot = len(x)
        _, plat, cache, logits = self._avant(x)
        probas = self._softmax(logits)
        perte = float(-np.log(probas[np.arange(lot), y] + 1e-12).mean())

        # Gradient de l'entropie croisée par rapport aux logits.
        dlogits = probas.copy()
        dlogits[np.arange(lot), y] -= 1
        dlogits /= lot

        gradients = {}
        gradients["W2"] = cache.T @ dlogits
        gradients["b2"] = dlogits.sum(axis=0)

        dcache = (dlogits @ p["W2"].T) * (1 - cache**2)  # dérivée de tanh
        gradients["W1"] = plat.T @ dcache
        gradients["b1"] = dcache.sum(axis=0)

        dplat = dcache @ p["W1"].T
        demb = dplat.reshape(lot, self.contexte, self.dimension_embedding)
        gradients["embedding"] = np.zeros_like(p["embedding"])
        np.add.at(gradients["embedding"], x, demb)

        # Adam : moyenne mobile du gradient et de son carré.
        self._etape_adam += 1
        beta1, beta2, eps = 0.9, 0.999, 1e-8
        for nom, parametre in p.items():
            g = gradients[nom]
            self._m[nom] = beta1 * self._m[nom] + (1 - beta1) * g
            self._v[nom] = beta2 * self._v[nom] + (1 - beta2) * g**2
            m_corrige = self._m[nom] / (1 - beta1**self._etape_adam)
            v_corrige = self._v[nom] / (1 - beta2**self._etape_adam)
            parametre -= taux * m_corrige / (np.sqrt(v_corrige) + eps)
        return perte

    def entrainer(
        self,
        texte: str,
        etapes: int = 3000,
        taille_lot: int = 256,
        taux: float = 0.01,
        graine: int = 0,
        afficher_toutes: int = 500,
    ) -> list[float]:
        x, y = self.exemples(texte)
        rng = np.random.default_rng(graine)
        historique = []
        for etape in range(1, etapes + 1):
            indices = rng.integers(0, len(x), size=min(taille_lot, len(x)))
            # Le taux d'apprentissage décroît jusqu'à 10 % de sa valeur
            # initiale, pour affiner les poids en fin d'entraînement.
            taux_etape = taux * (1 - 0.9 * (etape - 1) / max(etapes - 1, 1))
            perte = self._un_pas(x[indices], y[indices], taux_etape)
            if etape == 1 or etape % afficher_toutes == 0 or etape == etapes:
                historique.append(perte)
                print(f"étape {etape:5d}/{etapes}  perte du lot : {perte:.4f}")
        return historique

    # -- Génération ---------------------------------------------------------
    def generer(
        self, debut: str = "bonjour", longueur: int = 200,
        temperature: float = 0.8, graine: int | None = None,
    ) -> str:
        rng = np.random.default_rng(graine)
        texte = debut.lower()
        contexte = (" " * self.contexte + texte)[-self.contexte:]
        for _ in range(longueur):
            x = np.array([self.encoder(contexte)])
            _, _, _, logits = self._avant(x)
            probas = self._softmax(logits / max(temperature, 1e-6))[0]
            suivant = self.vocabulaire[int(rng.choice(len(probas), p=probas))]
            texte += suivant
            contexte = (contexte + suivant)[-self.contexte:]
        return texte

    # -- Sauvegarde ---------------------------------------------------------
    def sauvegarder(self, chemin: str | Path) -> None:
        donnees = {
            "vocabulaire": self.vocabulaire,
            "contexte": self.contexte,
            "dimension_embedding": self.dimension_embedding,
            "dimension_cachee": self.dimension_cachee,
            "parametres": {
                nom: np.round(p, 6).tolist() for nom, p in self.parametres.items()
            },
        }
        Path(chemin).write_text(
            json.dumps(donnees, ensure_ascii=False), encoding="utf-8"
        )

    @classmethod
    def charger(cls, chemin: str | Path) -> "ModeleLangage":
        donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
        modele = cls(
            donnees["vocabulaire"],
            contexte=donnees["contexte"],
            dimension_embedding=donnees["dimension_embedding"],
            dimension_cachee=donnees["dimension_cachee"],
        )
        modele.parametres = {
            nom: np.array(valeurs, dtype=float)
            for nom, valeurs in donnees["parametres"].items()
        }
        return modele


def vocabulaire_depuis(texte: str) -> list[str]:
    return sorted(set(texte.lower()))
