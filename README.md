# IA entraînée de zéro

Une petite intelligence artificielle — un modèle de langage caractère par
caractère — **entraînée de zéro**, sans modèle pré-entraîné et sans framework
d'apprentissage automatique (pas de PyTorch, pas de TensorFlow, pas de
scikit-learn). Les embeddings, la propagation avant, la rétropropagation,
l'entropie croisée et l'optimiseur Adam sont écrits à la main dans
[`modele.py`](modele.py). NumPy ne sert qu'au calcul matriciel.

## Comment ça marche

Le modèle reçoit les 16 derniers caractères et prédit le suivant :

```
contexte (16 caractères)
  -> embeddings (24 nombres par caractère)
  -> couche cachée de 128 neurones (tanh)
  -> softmax sur les 62 caractères du vocabulaire
  -> caractère suivant
```

Au départ, tous les poids sont aléatoires : le modèle ne sait rien.
L'entraînement ajuste ces poids, erreur après erreur, pour mieux prédire
le caractère suivant dans le corpus.

## Le corpus : de la vraie littérature française

Le modèle actuel est entraîné sur **600 640 caractères de vrai texte
français du domaine public**, échantillonnés dans tout chaque roman :

- Victor Hugo, *Notre-Dame de Paris* (1831) — environ 300 000 caractères
- Jules Verne, *Vingt mille lieues sous les mers* (1870) — environ
  300 000 caractères

Sources : [Project Gutenberg n°19657](https://www.gutenberg.org/ebooks/19657)
et [n°54873](https://www.gutenberg.org/ebooks/54873). Le script
[`preparer_corpus_litterature.py`](preparer_corpus_litterature.py) retire
les en-têtes Gutenberg, les tables des matières et les illustrations,
puis normalise la typographie (minuscules, apostrophes droites). Le
résultat est dans [`data/corpus_litterature.txt`](data/corpus_litterature.txt).

Les versions précédentes entraînaient sur un corpus synthétique
([`preparer_corpus.py`](preparer_corpus.py), toujours dans le dépôt) :
phrases grammaticalement correctes mais au sens surréaliste. Le vrai
texte est beaucoup plus riche — et beaucoup plus difficile à prédire.

## Résultat de l'entraînement inclus

Le fichier [`modele.json`](modele.json) contient les poids obtenus après
12 000 étapes d'entraînement. Dix pour cent des paragraphes ont été mis
de côté : le modèle ne les a **jamais vus**, donc la perte de validation
mesure une vraie généralisation.

- **58 766 paramètres** (à comparer aux milliards des grands modèles)
- perte de validation avant entraînement : **4,12** (devinette au hasard)
- perte de validation après entraînement : **1,71**

Cette perte est plus élevée que sur le corpus synthétique (0,39), et
c'est normal : le français littéraire réel est imprévisible, là où des
phrases fabriquées par combinaisons se répètent. Le modèle a appris
l'orthographe, les accents, la ponctuation et le vocabulaire de Hugo et
Verne (« capitaine nemo », « cathédrale », « architecture »…), mais avec
58 766 paramètres et 16 caractères de contexte, il invente encore
beaucoup de mots. Exemple généré à partir de « le capitaine nemo »
(température 0,5) :

> le capitaine nemo, mais aix goutes la norin de m'avait et l'esplobres
> les de l'architecture surtant les fait-être comme la parade de
> l'architecture de ces de la pois trois au de la porte…

On reconnaît la musique du français du XIXe siècle, pas encore le sens.
C'est exactement là que les grands modèles gagnent : plus de contexte
(l'attention des Transformers), plus de paramètres, plus de texte.

## Utilisation

```bash
pip install -r requirements.txt

# Ré-entraîner de zéro sur le corpus littéraire (environ 7 minutes)
python3 entrainer.py --etapes 12000

# Ou ré-entraîner sur l'ancien corpus synthétique
python3 preparer_corpus.py
python3 entrainer.py --corpus data/corpus.txt --etapes 15000

# Générer du texte avec le modèle entraîné
python3 generer.py "le capitaine nemo" --longueur 200 --temperature 0.6
python3 generer.py "dans la cathédrale" --temperature 0.5
```

Pour reconstruire le corpus littéraire, télécharge les textes bruts
UTF-8 depuis les pages Gutenberg ci-dessus, puis :

```bash
python3 preparer_corpus_litterature.py pg19657.txt pg54873.txt
```

La température règle le hasard : basse, le modèle est prudent ; haute,
il devient créatif, parfois jusqu'à l'absurde.

## Pour aller plus loin

- Passer à un vrai Transformer avec attention (contexte beaucoup plus long)
- Entraîner plus longtemps, sur les romans entiers et d'autres auteurs
  du domaine public (Maupassant, Dumas, Balzac…)
- Découper le texte en sous-mots plutôt qu'en caractères

## Tests

```bash
python3 -m pytest
```
