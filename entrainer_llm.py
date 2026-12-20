"""Entraîne notre mini-LLM de zéro : BPE + grand Transformer, texte + code.

Corpus : le corpus complet (texte français Hugo/Verne + code Python)
plus le corpus de code en 32 langages. Le tokenizer BPE est entraîné
de zéro sur ce corpus, puis un Transformer causal (contexte 128 tokens,
dimension 128, 3 couches, environ un million de paramètres) est
entraîné de zéro, poids aléatoires, rétropropagation manuelle en NumPy.
Aucun modèle pré-entraîné n'intervient à aucune étape.

Usage :
    python3 entrainer_llm.py --etapes 1200
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np

from tokenizer_bpe import TokenizerBPE
from transformer import Transformer

RACINE = Path(__file__).parent


def charger_corpus() -> str:
    texte = (RACINE / "data" / "corpus_complet.txt").read_text(encoding="utf-8")
    code = (RACINE / "data" / "code_multilangage.txt").read_text(encoding="utf-8")
    return texte + "\n" + code


def main() -> None:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("--etapes", type=int, default=1200)
    parseur.add_argument("--vocabulaire", type=int, default=1536)
    parseur.add_argument("--lot", type=int, default=24)
    parseur.add_argument("--contexte", type=int, default=128)
    parseur.add_argument("--dimension", type=int, default=128)
    parseur.add_argument("--couches", type=int, default=3)
    parseur.add_argument("--tetes", type=int, default=4)
    parseur.add_argument("--reprendre", action="store_true",
                         help="reprendre depuis llm_checkpoint.npz si présent")
    args = parseur.parse_args()

    corpus = charger_corpus()
    print(f"corpus : {len(corpus)} caractères", flush=True)

    chemin_tokenizer = RACINE / f"tokenizer_{args.vocabulaire}.json"
    if chemin_tokenizer.exists():
        tokenizer = TokenizerBPE.charger(chemin_tokenizer)
        print("tokenizer BPE chargé depuis le cache", flush=True)
    else:
        debut = time.time()
        tokenizer = TokenizerBPE.entrainer(corpus, taille_vocabulaire=args.vocabulaire)
        tokenizer.sauvegarder(chemin_tokenizer)
        print(f"tokenizer BPE entraîné en {time.time() - debut:.0f}s : "
              f"{len(tokenizer.vocabulaire)} tokens", flush=True)

    debut = time.time()
    ids = np.array(tokenizer.encoder(corpus), dtype=np.int64)
    print(f"corpus encodé : {len(ids)} tokens "
          f"({len(corpus) / len(ids):.2f} caractères/token) "
          f"en {time.time() - debut:.0f}s", flush=True)

    coupure = int(len(ids) * 0.95)
    ids_entrainement, ids_validation = ids[:coupure], ids[coupure:]

    modele = Transformer(tokenizer.vocabulaire, contexte=args.contexte,
                         dimension=args.dimension, tetes=args.tetes,
                         couches=args.couches)
    print(f"modèle : {modele.nombre_parametres()} paramètres, "
          f"contexte {args.contexte} tokens", flush=True)

    chemin_modele = RACINE / "llm.json"
    chemin_checkpoint = RACINE / "llm_checkpoint.npz"
    etape_debut = 0
    if args.reprendre and chemin_checkpoint.exists():
        donnees = np.load(chemin_checkpoint)
        etape_debut = int(donnees["etape"])
        for nom in modele.parametres:
            modele.parametres[nom] = donnees["p_" + nom].astype(np.float32)
            modele._m[nom] = donnees["m_" + nom].astype(np.float32)
            modele._v[nom] = donnees["v_" + nom].astype(np.float32)
        modele._etape_adam = etape_debut
        print(f"reprise depuis l'étape {etape_debut}", flush=True)
    print(f"validation avant : {modele.evaluer(ids_validation, fenetres=60):.4f}",
          flush=True)

    def rappel(m, etape):
        # Checkpoint binaire (poids + état Adam) tous les 100 pas : si la
        # machine redémarre, on reprend sans perdre l'entraînement.
        if etape % 100 == 0:
            contenu = {"etape": np.array(etape)}
            for nom in m.parametres:
                contenu["p_" + nom] = m.parametres[nom]
                contenu["m_" + nom] = m._m[nom]
                contenu["v_" + nom] = m._v[nom]
            np.savez(chemin_checkpoint, **contenu)
            print(f"  checkpoint sauvegardé à l'étape {etape}", flush=True)

    modele.entrainer(ids_entrainement, etapes=args.etapes,
                     taille_lot=args.lot, taux=0.003,
                     afficher_toutes=50, rappel=rappel,
                     etape_debut=etape_debut)
    modele.sauvegarder(chemin_modele)
    print(f"validation après : {modele.evaluer(ids_validation, fenetres=60):.4f}",
          flush=True)
    print(f"modèle sauvegardé dans {chemin_modele}", flush=True)


if __name__ == "__main__":
    main()
