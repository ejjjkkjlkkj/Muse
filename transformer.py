"""Un Transformer causal entraîné de zéro, écrit à la main en NumPy.

C'est l'architecture des grands modèles de langage, en miniature :
embeddings de caractères + embeddings de position, attention causale
multi-têtes (chaque caractère regarde les précédents, jamais les
suivants), connexions résiduelles, normalisation de couche (LayerNorm),
réseau feed-forward, et la rétropropagation complète de tout cela,
dérivée et codée à la main. Aucun framework d'apprentissage automatique,
aucun poids pré-entraîné : NumPy ne sert qu'au calcul matriciel.

Le modèle est multi-domaine : entraîné sur du texte français et du code
Python mélangés, avec des marqueurs « ### texte » et « ### code » pour
choisir le mode de génération.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


def _softmax(x: np.ndarray, axe: int = -1) -> np.ndarray:
    stable = x - x.max(axis=axe, keepdims=True)
    exp = np.exp(stable)
    return exp / exp.sum(axis=axe, keepdims=True)


class Transformer:
    def __init__(
        self,
        vocabulaire: list[str],
        contexte: int = 64,
        dimension: int = 80,
        tetes: int = 4,
        couches: int = 2,
        graine: int = 42,
        dtype=np.float32,
    ) -> None:
        assert dimension % tetes == 0
        self.vocabulaire = vocabulaire
        self.index = {c: i for i, c in enumerate(vocabulaire)}
        self.contexte = contexte
        self.dimension = dimension
        self.tetes = tetes
        self.couches = couches
        self.dtype = dtype
        d = dimension
        rng = np.random.default_rng(graine)

        def poids(*forme, echelle=None):
            echelle = echelle or math.sqrt(2 / (forme[0] + forme[1]))
            return (rng.normal(0, echelle, size=forme)).astype(dtype)

        p: dict[str, np.ndarray] = {
            "embedding": (rng.normal(0, 0.02, size=(len(vocabulaire), d))).astype(dtype),
            "position": (rng.normal(0, 0.02, size=(contexte, d))).astype(dtype),
            "ln_final_g": np.ones(d, dtype=dtype),
            "ln_final_b": np.zeros(d, dtype=dtype),
            "sortie_W": poids(d, len(vocabulaire)),
            "sortie_b": np.zeros(len(vocabulaire), dtype=dtype),
        }
        for i in range(couches):
            pre = f"couche{i}_"
            p[pre + "ln1_g"] = np.ones(d, dtype=dtype)
            p[pre + "ln1_b"] = np.zeros(d, dtype=dtype)
            for nom in ("Wq", "Wk", "Wv", "Wo"):
                p[pre + nom] = poids(d, d)
                p[pre + "b" + nom[1]] = np.zeros(d, dtype=dtype)
            p[pre + "ln2_g"] = np.ones(d, dtype=dtype)
            p[pre + "ln2_b"] = np.zeros(d, dtype=dtype)
            p[pre + "W1"] = poids(d, 4 * d)
            p[pre + "b1"] = np.zeros(4 * d, dtype=dtype)
            p[pre + "W2"] = poids(4 * d, d)
            p[pre + "b2"] = np.zeros(d, dtype=dtype)
        self.parametres = p
        self._m = {k: np.zeros_like(v) for k, v in p.items()}
        self._v = {k: np.zeros_like(v) for k, v in p.items()}
        self._etape_adam = 0
        self._masque = np.triu(
            np.ones((contexte, contexte), dtype=bool), k=1)

    # -- Encodage ----------------------------------------------------------
    def encoder(self, texte: str) -> list[int]:
        inconnu = self.index.get(" ", 0)
        return [self.index.get(c, inconnu) for c in texte]

    def nombre_parametres(self) -> int:
        return sum(p.size for p in self.parametres.values())

    # -- LayerNorm ---------------------------------------------------------
    @staticmethod
    def _ln_avant(x, g, b):
        moyenne = x.mean(axis=-1, keepdims=True)
        centre = x - moyenne
        variance = (centre**2).mean(axis=-1, keepdims=True)
        ecart = np.sqrt(variance + 1e-5)
        normalise = centre / ecart
        return normalise * g + b, (normalise, ecart, g)

    @staticmethod
    def _ln_arriere(dy, cache):
        normalise, ecart, g = cache
        d = dy.shape[-1]
        dg = (dy * normalise).sum(axis=tuple(range(dy.ndim - 1)))
        db = dy.sum(axis=tuple(range(dy.ndim - 1)))
        dnormalise = dy * g
        dx = (dnormalise
              - dnormalise.mean(axis=-1, keepdims=True)
              - normalise * (dnormalise * normalise).mean(axis=-1, keepdims=True)
              ) / ecart
        return dx, dg, db

    # -- Propagation avant --------------------------------------------------
    def _avant(self, x: np.ndarray):
        """x : indices (lot, temps). Retourne logits et cache pour le retour."""
        p, d = self.parametres, self.dimension
        lot, temps = x.shape
        tetes, dim_tete = self.tetes, d // self.tetes
        h = p["embedding"][x] + p["position"][:temps]
        caches = []
        for i in range(self.couches):
            pre = f"couche{i}_"
            entree = h
            n1, cache_ln1 = self._ln_avant(h, p[pre + "ln1_g"], p[pre + "ln1_b"])

            def projeter(nom):
                brut = n1 @ p[pre + nom] + p[pre + "b" + nom[1]]
                return brut.reshape(lot, temps, tetes, dim_tete).transpose(0, 2, 1, 3)

            q, k, v = projeter("Wq"), projeter("Wk"), projeter("Wv")
            scores = q @ k.transpose(0, 1, 3, 2) / math.sqrt(dim_tete)
            scores = np.where(self._masque[:temps, :temps], -1e9, scores)
            attention = _softmax(scores, axe=-1)
            contexte_attn = attention @ v                     # (lot,tetes,temps,dim_tete)
            concat = contexte_attn.transpose(0, 2, 1, 3).reshape(lot, temps, d)
            h = entree + concat @ p[pre + "Wo"] + p[pre + "bo"]

            entree2 = h
            n2, cache_ln2 = self._ln_avant(h, p[pre + "ln2_g"], p[pre + "ln2_b"])
            cache_mlp = np.maximum(0, n2 @ p[pre + "W1"] + p[pre + "b1"])
            h = entree2 + cache_mlp @ p[pre + "W2"] + p[pre + "b2"]
            caches.append((cache_ln1, n1, q, k, v, attention, concat,
                           cache_ln2, n2, cache_mlp))
        n_final, cache_ln_final = self._ln_avant(
            h, p["ln_final_g"], p["ln_final_b"])
        logits = n_final @ p["sortie_W"] + p["sortie_b"]
        return logits, (caches, cache_ln_final, n_final)

    def perte(self, x: np.ndarray, y: np.ndarray) -> float:
        logits, _ = self._avant(x)
        probas = _softmax(logits.reshape(-1, len(self.vocabulaire)))
        return float(-np.log(probas[np.arange(len(y.ravel())), y.ravel()]
                             + 1e-12).mean())

    # -- Rétropropagation ----------------------------------------------------
    def perte_et_gradients(self, x: np.ndarray, y: np.ndarray):
        p, d = self.parametres, self.dimension
        lot, temps = x.shape
        tetes, dim_tete = self.tetes, d // self.tetes
        logits, (caches, cache_ln_final, n_final) = self._avant(x)
        probas = _softmax(logits.reshape(-1, len(self.vocabulaire)))
        perte = float(-np.log(probas[np.arange(len(y.ravel())), y.ravel()]
                              + 1e-12).mean())

        dlogits = probas.copy()
        dlogits[np.arange(len(y.ravel())), y.ravel()] -= 1
        dlogits = (dlogits / len(y.ravel())).reshape(lot, temps, -1)

        g: dict[str, np.ndarray] = {}
        g["sortie_W"] = n_final.reshape(-1, d).T @ dlogits.reshape(-1, dlogits.shape[-1])
        g["sortie_b"] = dlogits.sum(axis=(0, 1))
        dh, g["ln_final_g"], g["ln_final_b"] = self._ln_arriere(
            dlogits @ p["sortie_W"].T, cache_ln_final)

        for i in reversed(range(self.couches)):
            pre = f"couche{i}_"
            (cache_ln1, n1, q, k, v, attention, concat,
             cache_ln2, n2, cache_mlp) = caches[i]

            # Branche feed-forward (résiduel + MLP)
            dsortie_mlp = dh
            g[pre + "W2"] = cache_mlp.reshape(-1, 4 * d).T @ dsortie_mlp.reshape(-1, d)
            g[pre + "b2"] = dsortie_mlp.sum(axis=(0, 1))
            dcache = (dsortie_mlp @ p[pre + "W2"].T) * (cache_mlp > 0)
            g[pre + "W1"] = n2.reshape(-1, d).T @ dcache.reshape(-1, 4 * d)
            g[pre + "b1"] = dcache.sum(axis=(0, 1))
            dn2, g[pre + "ln2_g"], g[pre + "ln2_b"] = self._ln_arriere(
                dcache @ p[pre + "W1"].T, cache_ln2)
            dh = dh + dn2

            # Branche attention (résiduel + attention causale multi-têtes)
            dproj = dh
            g[pre + "Wo"] = concat.reshape(-1, d).T @ dproj.reshape(-1, d)
            g[pre + "bo"] = dproj.sum(axis=(0, 1))
            dconcat = (dproj @ p[pre + "Wo"].T).reshape(
                lot, temps, tetes, dim_tete).transpose(0, 2, 1, 3)
            dattention = dconcat @ v.transpose(0, 1, 3, 2)
            dv = attention.transpose(0, 1, 3, 2) @ dconcat
            dscores = attention * (
                dattention - (dattention * attention).sum(axis=-1, keepdims=True))
            dscores = np.where(self._masque[:temps, :temps], 0, dscores)
            dq = dscores @ k / math.sqrt(dim_tete)
            dk = dscores.transpose(0, 1, 3, 2) @ q / math.sqrt(dim_tete)

            dn1 = np.zeros_like(n1)
            for nom, dbrut in (("Wq", dq), ("Wk", dk), ("Wv", dv)):
                dplat = dbrut.transpose(0, 2, 1, 3).reshape(lot, temps, d)
                g[pre + nom] = n1.reshape(-1, d).T @ dplat.reshape(-1, d)
                g[pre + "b" + nom[1]] = dplat.sum(axis=(0, 1))
                dn1 += dplat @ p[pre + nom].T
            dn1_ln, g[pre + "ln1_g"], g[pre + "ln1_b"] = self._ln_arriere(
                dn1, cache_ln1)
            dh = dh + dn1_ln

        g["embedding"] = np.zeros_like(p["embedding"])
        np.add.at(g["embedding"], x, dh)
        g["position"] = np.zeros_like(p["position"])
        g["position"][:temps] = dh.sum(axis=0)
        return perte, g

    # -- Entraînement ---------------------------------------------------------
    def _un_pas(self, x, y, taux: float) -> float:
        perte, gradients = self.perte_et_gradients(x, y)
        # Écrêtage du gradient : évite les explosions en début d'entraînement.
        norme = math.sqrt(sum(float((gr.astype(np.float64)**2).sum())
                              for gr in gradients.values()))
        if norme > 1.0:
            gradients = {k: gr / norme for k, gr in gradients.items()}
        self._etape_adam += 1
        beta1, beta2, eps = 0.9, 0.999, 1e-8
        for nom, parametre in self.parametres.items():
            gr = gradients[nom].astype(self.dtype)
            self._m[nom] = beta1 * self._m[nom] + (1 - beta1) * gr
            self._v[nom] = beta2 * self._v[nom] + (1 - beta2) * gr**2
            m_corrige = self._m[nom] / (1 - beta1**self._etape_adam)
            v_corrige = self._v[nom] / (1 - beta2**self._etape_adam)
            parametre -= (taux * m_corrige
                          / (np.sqrt(v_corrige) + eps)).astype(self.dtype)
        return perte

    def entrainer(self, ids: np.ndarray, etapes: int = 4000,
                  taille_lot: int = 32, taux: float = 0.003,
                  graine: int = 0, afficher_toutes: int = 500,
                  rappel=None, etape_debut: int = 0) -> list[float]:
        """ids : le corpus entier encodé. Fenêtres aléatoires de `contexte`.

        `etape_debut` permet de reprendre un entraînement interrompu :
        le calendrier de taux d'apprentissage reste celui du total visé.
        """
        rng = np.random.default_rng(graine + etape_debut)
        historique = []
        for etape in range(etape_debut + 1, etapes + 1):
            debuts = rng.integers(0, len(ids) - self.contexte - 1,
                                  size=taille_lot)
            x = np.stack([ids[d:d + self.contexte] for d in debuts])
            y = np.stack([ids[d + 1:d + self.contexte + 1] for d in debuts])
            # Échauffement linéaire puis décroissance cosinus du taux.
            if etape <= 100:
                taux_etape = taux * etape / 100
            else:
                avancement = (etape - 100) / max(etapes - 100, 1)
                taux_etape = taux * (0.1 + 0.9 * 0.5
                                     * (1 + math.cos(math.pi * avancement)))
            perte = self._un_pas(x, y, taux_etape)
            if etape == 1 or etape % afficher_toutes == 0 or etape == etapes:
                historique.append(perte)
                print(f"étape {etape:5d}/{etapes}  perte du lot : {perte:.4f}",
                      flush=True)
                if rappel is not None:
                    rappel(self, etape)
        return historique

    def evaluer(self, ids: np.ndarray, fenetres: int = 200,
                graine: int = 99) -> float:
        rng = np.random.default_rng(graine)
        debuts = rng.integers(0, len(ids) - self.contexte - 1, size=fenetres)
        x = np.stack([ids[d:d + self.contexte] for d in debuts])
        y = np.stack([ids[d + 1:d + self.contexte + 1] for d in debuts])
        return self.perte(x, y)

    # -- Génération -----------------------------------------------------------
    def generer(self, debut: str, longueur: int = 300,
                temperature: float = 0.8, graine: int | None = None) -> str:
        rng = np.random.default_rng(graine)
        ids = self.encoder(debut)
        for _ in range(longueur):
            contexte = ids[-self.contexte:]
            x = np.array([contexte])
            logits, _ = self._avant(x)
            probas = _softmax(
                (logits[0, -1] / max(temperature, 1e-6)).astype(np.float64))
            ids.append(int(rng.choice(len(probas), p=probas)))
        return "".join(self.vocabulaire[i] for i in ids)

    # -- Sauvegarde -------------------------------------------------------------
    def sauvegarder(self, chemin: str | Path) -> None:
        donnees = {
            "vocabulaire": self.vocabulaire,
            "contexte": self.contexte,
            "dimension": self.dimension,
            "tetes": self.tetes,
            "couches": self.couches,
            "parametres": {nom: np.round(p.astype(np.float64), 6).tolist()
                           for nom, p in self.parametres.items()},
        }
        Path(chemin).write_text(json.dumps(donnees, ensure_ascii=False),
                                encoding="utf-8")

    @classmethod
    def charger(cls, chemin: str | Path) -> "Transformer":
        donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
        modele = cls(donnees["vocabulaire"], contexte=donnees["contexte"],
                     dimension=donnees["dimension"], tetes=donnees["tetes"],
                     couches=donnees["couches"])
        modele.parametres = {nom: np.array(v, dtype=np.float32)
                             for nom, v in donnees["parametres"].items()}
        return modele
