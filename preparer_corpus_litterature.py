"""Prépare un corpus de vraie littérature française du domaine public.

Sources (Project Gutenberg, auteurs morts depuis plus de 70 ans) :
- Victor Hugo, « Notre-Dame de Paris » (1831), ebook n°19657
  https://www.gutenberg.org/ebooks/19657
- Jules Verne, « Vingt mille lieues sous les mers » (1870), ebook n°54873
  https://www.gutenberg.org/ebooks/54873

Le script prend les fichiers texte brut téléchargés depuis ces pages,
retire l'en-tête et le pied de page Project Gutenberg, nettoie la
typographie (minuscules, apostrophes droites, guillemets simplifiés),
puis échantillonne des paragraphes répartis dans tout chaque livre pour
obtenir un corpus d'environ 600 000 caractères de vrai français littéraire.

Usage :
    python3 preparer_corpus_litterature.py hugo.txt verne.txt
"""

import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
CARACTERES_PAR_LIVRE = 300_000

REMPLACEMENTS = {
    "’": "'", "‘": "'", "«": '"', "»": '"', "“": '"', "”": '"',
    "—": "-", "–": "-", "œ": "oe", "æ": "ae", "…": "...",
    "\u00a0": " ", "_": "", "*": "",
}
AUTORISES = set("abcdefghijklmnopqrstuvwxyzàâäçèéêëîïôöùûüÿ0123456789"
                " \n'.,;:!?()-\"")


def retirer_entete_gutenberg(texte: str) -> str:
    debut = re.search(r"\*\*\* START OF.*?\*\*\*", texte, re.DOTALL)
    fin = re.search(r"\*\*\* END OF.*?\*\*\*", texte, re.DOTALL)
    if debut:
        texte = texte[debut.end():]
    if fin:
        texte = texte[:fin.start()]
    return texte


def nettoyer(texte: str) -> str:
    texte = retirer_entete_gutenberg(texte)
    texte = re.sub(r"\[Illustration[^\]]*\]", " ", texte, flags=re.IGNORECASE)
    texte = re.sub(r"\[\d+\]", " ", texte)  # appels de notes
    for avant, apres in REMPLACEMENTS.items():
        texte = texte.replace(avant, apres)
    texte = texte.lower()
    # Paragraphes : les retours à la ligne simples sont des coupures de
    # mise en page, les lignes vides séparent les paragraphes.
    paragraphes = []
    for bloc in re.split(r"\n\s*\n", texte):
        bloc = " ".join(bloc.split())
        bloc = "".join(c if c in AUTORISES else " " for c in bloc)
        bloc = re.sub(r" +", " ", bloc).strip()
        # Écarter titres, tables des matières et fragments trop courts :
        # on ne garde que des paragraphes de prose. Une table des matières
        # se reconnaît à ses nombreux numéros de chapitres en chiffres romains.
        chiffres_romains = len(re.findall(
            r"\b(?:i{1,3}|iv|v|vi{1,3}|ix|x{1,3})\b", bloc))
        if (len(bloc) >= 200 and bloc.count(" ") >= 30
                and chiffres_romains < 6
                and "table des matières" not in bloc):
            paragraphes.append(bloc)
    return "\n".join(paragraphes)


def echantillonner(texte: str, maximum: int) -> str:
    """Garde des paragraphes répartis dans tout le livre, pas que le début."""
    if len(texte) <= maximum:
        return texte
    paragraphes = texte.split("\n")
    choisis, total = [], 0
    # Parcours à pas régulier sur l'ensemble des paragraphes.
    pas = len(texte) / maximum
    position = 0.0
    index_par_caractere = []
    compteur = 0
    for i, p in enumerate(paragraphes):
        index_par_caractere.append((compteur, i))
        compteur += len(p) + 1
    while total < maximum and position < len(texte):
        cible = int(position)
        i = max(j for debut, j in index_par_caractere if debut <= cible)
        if paragraphes[i] not in choisis:
            choisis.append(paragraphes[i])
            total += len(paragraphes[i]) + 1
        position += pas * 200  # avancer d'environ un paragraphe moyen
    return "\n".join(choisis)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    morceaux = []
    for chemin in sys.argv[1:]:
        brut = Path(chemin).read_bytes()
        for encodage in ("utf-8", "iso-8859-1"):
            try:
                texte = brut.decode(encodage)
                break
            except UnicodeDecodeError:
                continue
        propre = echantillonner(nettoyer(texte), CARACTERES_PAR_LIVRE)
        print(f"{chemin} : {len(propre)} caractères gardés")
        morceaux.append(propre)
    corpus = "\n".join(morceaux) + "\n"
    sortie = RACINE / "data" / "corpus_litterature.txt"
    sortie.write_text(corpus, encoding="utf-8")
    print(f"corpus littéraire écrit : {len(corpus)} caractères, "
          f"vocabulaire : {len(set(corpus))} caractères distincts")


if __name__ == "__main__":
    main()
