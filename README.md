# IA entraînée de zéro

Une petite intelligence artificielle — un modèle de langage caractère par
caractère — **entraînée de zéro**, sans modèle pré-entraîné et sans framework
d'apprentissage automatique (pas de PyTorch, pas de TensorFlow, pas de
scikit-learn). Les embeddings, la propagation avant, la rétropropagation,
l'entropie croisée et l'optimiseur Adam sont écrits à la main dans
[`modele.py`](modele.py). NumPy ne sert qu'au calcul matriciel.

## Comment ça marche

Le modèle reçoit les 12 derniers caractères et prédit le suivant :

```
contexte (12 caractères)
  -> embeddings (20 nombres par caractère)
  -> couche cachée de 96 neurones (tanh)
  -> softmax sur les 41 caractères du vocabulaire
  -> caractère suivant
```

Au départ, tous les poids sont aléatoires : le modèle ne sait rien.
L'entraînement ajuste ces poids, erreur après erreur, pour mieux prédire
le caractère suivant dans [`data/corpus.txt`](data/corpus.txt).

## Le corpus

Le corpus fait **235 841 caractères** (41 fois plus que la première
version). Il est construit de façon reproductible par
[`preparer_corpus.py`](preparer_corpus.py) :

1. [`data/corpus_base.txt`](data/corpus_base.txt) : des phrases françaises
   écrites à la main pour ce projet ;
2. 4 000 phrases générées par combinaisons grammaticales
   (personnes × verbes conjugués × objets × lieux × moments × raisons,
   plus des phrases sur les animaux, la science et des dialogues).

Rien n'est copié d'internet : le texte est synthétique ou écrit pour ce
projet. Les phrases sont grammaticalement correctes, même si leur sens
est parfois surréaliste — c'est le prix d'un corpus fabriqué par
combinaisons, et le modèle hérite de ce style.

## Résultat de l'entraînement inclus

Le fichier [`modele.json`](modele.json) contient les poids obtenus après
un entraînement réel de 15 000 étapes. Dix pour cent des lignes du corpus
ont été mises de côté : le modèle ne les a **jamais vues** pendant
l'entraînement, donc la perte de validation mesure une vraie
généralisation, pas de la mémorisation.

- **27 933 paramètres** (à comparer aux milliards des grands modèles)
- perte de validation avant entraînement : **3,72** (devinette au hasard)
- perte de validation après entraînement : **0,39**

Exemple de texte généré à partir de « chaque jour » (température 0,7) :

> chaque jour, tu expliques une idée sur la colline.
> nous réparons une histoire dans le jardin pour apprendre quelque chose de nouveau.
> nous décrivons la montagne pour préparer demain…

Le français est grammatical et varié, le sens reste celui d'un très petit
modèle : il imite la forme de la langue sans comprendre le monde. C'est
exactement le point de départ, à l'échelle minuscule, des grands modèles
de langage.

## Utilisation

```bash
pip install -r requirements.txt

# Reconstruire le corpus (optionnel, il est déjà dans data/)
python3 preparer_corpus.py

# Ré-entraîner de zéro (poids aléatoires -> modele.json)
python3 entrainer.py --etapes 15000

# Générer du texte avec le modèle entraîné
python3 generer.py "bonjour" --longueur 200
python3 generer.py "chaque jour" --temperature 0.7
```

La température règle le hasard : basse, le modèle est prudent et répète
ce qu'il connaît ; haute, il devient créatif, parfois jusqu'à l'absurde.

## Pour aller plus loin

- Remplacer le corpus synthétique par du vrai texte français libre
  (domaine public : Hugo, Verne, Maupassant…)
- Passer d'un modèle à contexte fixe à un vrai Transformer avec attention
- Découper le texte en mots ou en sous-mots plutôt qu'en caractères

## Tests

```bash
python3 -m pytest
```
