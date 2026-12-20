# IA entraînée de zéro

Une petite intelligence artificielle — un modèle de langage caractère par
caractère — **entraînée de zéro**, sans modèle pré-entraîné et sans framework
d'apprentissage automatique (pas de PyTorch, pas de TensorFlow, pas de
scikit-learn). Les embeddings, la propagation avant, la rétropropagation,
l'entropie croisée et l'optimiseur Adam sont écrits à la main dans
[`modele.py`](modele.py). NumPy ne sert qu'au calcul matriciel.

## Comment ça marche

Le modèle reçoit les 8 derniers caractères et prédit le suivant :

```
contexte (8 caractères)
  -> embeddings (16 nombres par caractère)
  -> couche cachée de 64 neurones (tanh)
  -> softmax sur les 40 caractères du vocabulaire
  -> caractère suivant
```

Au départ, tous les poids sont aléatoires : le modèle ne sait rien.
L'entraînement ajuste ces poids, erreur après erreur, pour mieux prédire
le caractère suivant dans [`data/corpus.txt`](data/corpus.txt).

## Résultat de l'entraînement inclus

Le fichier [`modele.json`](modele.json) contient les poids obtenus après
un entraînement réel de 4 000 étapes sur le corpus fourni :

- **11 496 paramètres** (à comparer aux milliards des grands modèles)
- perte avant entraînement : **3,70** (le modèle devine au hasard)
- perte après entraînement : **0,07** (il a appris les motifs du corpus)

Exemple de texte généré à partir de « bonjour » (température 0,8) :

> bonjour, je suis pas née avec des connaissances. on m'a entraîné pour de vrai.
> je ne suis petit : quelques milliards.
> mais tout ce que je sais, je l'ai appris ici, dan…

On voit bien la limite d'un si petit modèle entraîné sur 5 600 caractères :
il imite la forme du français et recombine des morceaux appris, sans
vraiment comprendre. C'est exactement le point de départ, à l'échelle
minuscule, des grands modèles de langage.

## Utilisation

```bash
pip install -r requirements.txt

# Ré-entraîner de zéro (poids aléatoires -> modele.json)
python3 entrainer.py --etapes 4000

# Générer du texte avec le modèle entraîné
python3 generer.py "bonjour" --longueur 200
python3 generer.py "le chat" --temperature 0.5
```

La température règle le hasard : basse, le modèle est prudent et répète
ce qu'il connaît ; haute, il devient créatif, parfois jusqu'à l'absurde.

## Pour aller plus loin

- Agrandir `data/corpus.txt` (plus de texte = meilleur français)
- Augmenter le contexte, les embeddings ou la couche cachée dans `modele.py`
- Passer d'un modèle à contexte fixe à un vrai Transformer avec attention

## Tests

```bash
python3 -m pytest
```
