"""Construit le corpus complet texte + code pour le Transformer.

Trois sources, mélangées par blocs étiquetés pour que le modèle sache
dans quel mode il génère :
- « ### texte » : littérature française du domaine public
  (data/corpus_litterature.txt : Hugo et Verne, voir
  preparer_corpus_litterature.py) et les phrases de data/corpus_base.txt ;
- « ### code » : du vrai code Python — d'abord le code de ce projet,
  ensuite un échantillon de la bibliothèque standard de Python
  (licence PSF, librement réutilisable), pris sur la machine.

Résultat : data/corpus_complet.txt, environ 1,1 million de caractères.
"""

import random
import sysconfig
from pathlib import Path

RACINE = Path(__file__).parent
TAILLE_BLOC = 4000
CODE_MAXIMUM = 450_000


def blocs(texte: str, taille: int = TAILLE_BLOC) -> list[str]:
    return [texte[i:i + taille] for i in range(0, len(texte), taille)
            if len(texte[i:i + taille]) > 500]


def code_du_projet() -> str:
    morceaux = []
    for chemin in sorted(RACINE.glob("*.py")):
        morceaux.append(f"# fichier : {chemin.name}\n"
                        + chemin.read_text(encoding="utf-8"))
    return "\n\n".join(morceaux)


def code_bibliotheque_standard(maximum: int, graine: int = 7) -> str:
    racine = Path(sysconfig.get_paths()["stdlib"])
    fichiers = [c for c in racine.rglob("*.py")
                if "test" not in c.name and "__pycache__" not in str(c)
                and 2_000 < c.stat().st_size < 60_000]
    random.Random(graine).shuffle(fichiers)
    morceaux, total = [], 0
    for chemin in fichiers:
        if total >= maximum:
            break
        try:
            texte = chemin.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        texte = texte.replace("\t", "    ")
        # Écarter les lignes démesurées (données encodées, tables géantes).
        texte = "\n".join(l for l in texte.splitlines() if len(l) <= 200)
        morceaux.append(f"# module : {chemin.name}\n" + texte)
        total += len(texte)
    return "\n\n".join(morceaux)[:maximum]


def construire() -> str:
    litterature = (RACINE / "data" / "corpus_litterature.txt").read_text(
        encoding="utf-8")
    base = (RACINE / "data" / "corpus_base.txt").read_text(encoding="utf-8")
    code = code_du_projet() + "\n\n" + code_bibliotheque_standard(CODE_MAXIMUM)

    # Vocabulaire maîtrisé : ASCII imprimable + accents français.
    accents = set("àâäçèéêëîïôöùûüÿœæ")
    code = "".join(c if (32 <= ord(c) < 127 or c in "\n" or c in accents)
                   else " " for c in code)

    etiquetes = ([("### texte\n", b) for b in blocs(litterature + "\n" + base)]
                 + [("### code\n", b) for b in blocs(code)])
    random.Random(1234).shuffle(etiquetes)
    corpus = "\n".join(marqueur + bloc for marqueur, bloc in etiquetes)
    return corpus


if __name__ == "__main__":
    corpus = construire()
    sortie = RACINE / "data" / "corpus_complet.txt"
    sortie.write_text(corpus, encoding="utf-8")
    print(f"corpus complet écrit : {len(corpus)} caractères, "
          f"vocabulaire : {len(set(corpus))} caractères distincts, "
          f"{corpus.count('### texte')} blocs texte, "
          f"{corpus.count('### code')} blocs code")
