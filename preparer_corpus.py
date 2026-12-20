"""Construit un corpus français plus grand, de façon reproductible.

Le corpus final combine :
1. `data/corpus_base.txt` : les phrases écrites à la main au départ ;
2. des milliers de phrases générées par combinaisons grammaticales
   (personnes × verbes conjugués × objets × lieux × moments × raisons),
   avec une graine fixe pour que le résultat soit toujours le même.

Ce n'est pas du texte copié d'internet : tout est synthétique ou écrit
pour ce projet. L'objectif est d'exposer le modèle à beaucoup plus de
vocabulaire et de structures de phrases qu'avec les 5 600 caractères
d'origine, pour qu'il généralise au lieu de mémoriser.
"""

import random
from pathlib import Path

RACINE = Path(__file__).parent

# Pronoms et formes verbales : [je, tu, il/elle, nous, vous, ils/elles]
PRONOMS = ["je", "tu", "il", "elle", "nous", "vous", "ils", "elles"]
FORME = {"je": 0, "tu": 1, "il": 2, "elle": 2, "nous": 3, "vous": 4,
         "ils": 5, "elles": 5}

VERBES = {
    "lire": ["lis", "lis", "lit", "lisons", "lisez", "lisent"],
    "écrire": ["écris", "écris", "écrit", "écrivons", "écrivez", "écrivent"],
    "regarder": ["regarde", "regardes", "regarde", "regardons", "regardez", "regardent"],
    "écouter": ["écoute", "écoutes", "écoute", "écoutons", "écoutez", "écoutent"],
    "préparer": ["prépare", "prépares", "prépare", "préparons", "préparez", "préparent"],
    "chercher": ["cherche", "cherches", "cherche", "cherchons", "cherchez", "cherchent"],
    "trouver": ["trouve", "trouves", "trouve", "trouvons", "trouvez", "trouvent"],
    "aimer": ["aime", "aimes", "aime", "aimons", "aimez", "aiment"],
    "visiter": ["visite", "visites", "visite", "visitons", "visitez", "visitent"],
    "découvrir": ["découvre", "découvres", "découvre", "découvrons", "découvrez", "découvrent"],
    "apprendre": ["apprends", "apprends", "apprend", "apprenons", "apprenez", "apprennent"],
    "expliquer": ["explique", "expliques", "explique", "expliquons", "expliquez", "expliquent"],
    "raconter": ["raconte", "racontes", "raconte", "racontons", "racontez", "racontent"],
    "dessiner": ["dessine", "dessines", "dessine", "dessinons", "dessinez", "dessinent"],
    "construire": ["construis", "construis", "construit", "construisons", "construisez", "construisent"],
    "observer": ["observe", "observes", "observe", "observons", "observez", "observent"],
    "traverser": ["traverse", "traverses", "traverse", "traversons", "traversez", "traversent"],
    "ouvrir": ["ouvre", "ouvres", "ouvre", "ouvrons", "ouvrez", "ouvrent"],
    "fermer": ["ferme", "fermes", "ferme", "fermons", "fermez", "ferment"],
    "porter": ["porte", "portes", "porte", "portons", "portez", "portent"],
    "acheter": ["achète", "achètes", "achète", "achetons", "achetez", "achètent"],
    "nettoyer": ["nettoie", "nettoies", "nettoie", "nettoyons", "nettoyez", "nettoient"],
    "réparer": ["répare", "répares", "répare", "réparons", "réparez", "réparent"],
    "imaginer": ["imagine", "imagines", "imagine", "imaginons", "imaginez", "imaginent"],
    "inventer": ["invente", "inventes", "invente", "inventons", "inventez", "inventent"],
    "étudier": ["étudie", "étudies", "étudie", "étudions", "étudiez", "étudient"],
    "pratiquer": ["pratique", "pratiques", "pratique", "pratiquons", "pratiquez", "pratiquent"],
    "partager": ["partage", "partages", "partage", "partageons", "partagez", "partagent"],
    "protéger": ["protège", "protèges", "protège", "protégeons", "protégez", "protègent"],
    "choisir": ["choisis", "choisis", "choisit", "choisissons", "choisissez", "choisissent"],
    "suivre": ["suis", "suis", "suit", "suivons", "suivez", "suivent"],
    "rencontrer": ["rencontre", "rencontres", "rencontre", "rencontrons", "rencontrez", "rencontrent"],
    "aider": ["aide", "aides", "aide", "aidons", "aidez", "aident"],
    "garder": ["garde", "gardes", "garde", "gardons", "gardez", "gardent"],
    "montrer": ["montre", "montres", "montre", "montrons", "montrez", "montrent"],
    "utiliser": ["utilise", "utilises", "utilise", "utilisons", "utilisez", "utilisent"],
    "créer": ["crée", "crées", "crée", "créons", "créez", "créent"],
    "décrire": ["décris", "décris", "décrit", "décrivons", "décrivez", "décrivent"],
    "comprendre": ["comprends", "comprends", "comprend", "comprenons", "comprenez", "comprennent"],
    "préférer": ["préfère", "préfères", "préfère", "préférons", "préférez", "préfèrent"],
}

OBJETS = [
    "un livre", "une histoire", "la ville", "le jardin", "une lettre",
    "la musique", "un tableau", "la rivière", "une chanson", "le ciel",
    "les étoiles", "un ordinateur", "la langue française", "une carte",
    "le marché", "la forêt", "un pont", "la mer", "une machine",
    "le train", "la maison", "un programme", "les données", "une idée",
    "le soleil", "la lune", "un chemin", "la montagne", "une école",
    "le musée", "la bibliothèque", "un repas", "les enfants", "la pluie",
    "un bateau", "la gare", "une fenêtre", "le vent", "les oiseaux",
    "un secret", "la vérité", "une question", "la réponse", "un exemple",
    "les nombres", "une phrase", "le monde", "la nature", "un rêve",
]

LIEUX = [
    "dans le jardin", "à la bibliothèque", "sur la place",
    "près de la rivière", "dans la cuisine", "à l'école", "au marché",
    "dans la forêt", "sur le pont", "à la gare", "dans l'atelier",
    "au bord de la mer", "dans la rue calme", "à la maison",
    "dans le parc", "sur la colline", "dans le village", "à paris",
    "sous les arbres", "devant la fenêtre", "dans le train",
    "sur la plage", "dans la montagne", "au musée", "dans le bureau",
]

MOMENTS = [
    "le matin", "le soir", "chaque jour", "parfois", "souvent",
    "aujourd'hui", "demain", "hier soir", "le dimanche",
    "après le repas", "avant de partir", "pendant la semaine",
    "quand le soleil se lève", "quand la pluie tombe",
    "au début du printemps", "pendant l'été", "en automne",
    "les jours de fête", "après le travail", "avant la nuit",
]

RAISONS = [
    "parce que c'est important", "parce que cela rend heureux",
    "pour apprendre quelque chose de nouveau", "pour aider les autres",
    "parce que la curiosité fait avancer", "pour préparer demain",
    "parce que chaque petit progrès compte", "pour comprendre le monde",
    "parce que c'est beau", "pour partager un moment ensemble",
    "parce que les erreurs enseignent", "pour garder les souvenirs",
    "parce que le temps passe vite", "pour trouver une réponse",
    "parce que la patience finit par payer",
]

ADJECTIFS = [
    ("calme", "calme"), ("beau", "belle"), ("grand", "grande"),
    ("petit", "petite"), ("nouveau", "nouvelle"), ("ancien", "ancienne"),
    ("rapide", "rapide"), ("lent", "lente"), ("clair", "claire"),
    ("sombre", "sombre"), ("chaud", "chaude"), ("froid", "froide"),
    ("heureux", "heureuse"), ("curieux", "curieuse"),
    ("important", "importante"), ("simple", "simple"),
    ("difficile", "difficile"), ("précieux", "précieuse"),
]

# (nom avec article, genre m/f, habitat, nourriture ou trait)
ANIMAUX = [
    ("le chat", "m", "à la maison", "dort sur le tapis"),
    ("le chien", "m", "dans le jardin", "court après la balle"),
    ("l'oiseau", "m", "dans les arbres", "chante dès le matin"),
    ("le poisson", "m", "dans la rivière", "nage entre les pierres"),
    ("le cheval", "m", "dans le pré", "galope dans le vent"),
    ("la vache", "f", "dans le champ", "mange l'herbe verte"),
    ("la chèvre", "f", "sur la colline", "grimpe sur les rochers"),
    ("le renard", "m", "dans la forêt", "cherche sa nourriture la nuit"),
    ("la grenouille", "f", "près de l'étang", "saute dans l'eau claire"),
    ("l'abeille", "f", "dans les fleurs", "fabrique du miel doré"),
    ("le papillon", "m", "dans le jardin", "vole de fleur en fleur"),
    ("la tortue", "f", "près de la mer", "avance lentement mais sûrement"),
]

SUJETS = [
    "les étoiles", "le climat", "les plantes", "le corps humain",
    "les ordinateurs", "la gravité", "les océans", "le langage",
    "les nombres", "l'histoire", "la musique", "les machines",
    "la lumière", "les animaux", "la terre", "le cerveau",
    "les réseaux", "l'énergie", "les cartes", "le temps",
]

DIALOGUES = [
    ("bonjour, comment allez-vous aujourd'hui ?", "je vais très bien, merci, et vous ?"),
    ("où se trouve la gare, s'il vous plaît ?", "elle est au bout de la rue, à gauche."),
    ("quel temps fait-il dehors ?", "il fait beau, le ciel est bleu et le vent est doux."),
    ("pouvez-vous m'aider un moment ?", "bien sûr, avec plaisir, dites-moi ce qu'il vous faut."),
    ("à quelle heure part le train ?", "le train part à midi, depuis le quai numéro deux."),
    ("combien coûte ce livre ?", "ce livre coûte dix euros, mais il vaut bien plus."),
    ("as-tu fini ton travail ?", "presque, il me reste une dernière page à écrire."),
    ("que veux-tu manger ce soir ?", "je voudrais une soupe chaude et du pain frais."),
    ("pourquoi apprends-tu le français ?", "parce que j'aime cette langue et sa musique."),
    ("où sont les clés de la maison ?", "elles sont sur la table, à côté du livre rouge."),
    ("tu viens avec nous au marché ?", "oui, je prends mon sac et je vous rejoins."),
    ("comment s'appelle ce village ?", "il s'appelle beauval, il est près de la rivière."),
]


def phrase_action(rng: random.Random) -> str:
    pronom = rng.choice(PRONOMS)
    verbe = rng.choice(list(VERBES))
    forme = VERBES[verbe][FORME[pronom]]
    # Élision : je -> j' devant une voyelle.
    sujet = "j'" if pronom == "je" and forme[0] in "aeiouéè" else pronom + " "
    phrase = f"{sujet}{forme} {rng.choice(OBJETS)}"
    if rng.random() < 0.7:
        phrase += f" {rng.choice(LIEUX)}"
    if rng.random() < 0.45:
        phrase += f" {rng.choice(RAISONS)}"
    if rng.random() < 0.5:
        phrase = f"{rng.choice(MOMENTS)}, " + phrase
    return phrase + "."


def phrase_animal(rng: random.Random) -> str:
    nom, genre, habitat, trait = rng.choice(ANIMAUX)
    adj_m, adj_f = rng.choice(ADJECTIFS)
    adjectif = adj_m if genre == "m" else adj_f
    return (f"{nom} vit {habitat}. il est {adjectif} et il {trait}."
            if genre == "m" else
            f"{nom} vit {habitat}. elle est {adjectif} et elle {trait}.")


def phrase_science(rng: random.Random) -> str:
    sujet = rng.choice(SUJETS)
    modeles = [
        f"pour comprendre {sujet}, on observe, on mesure et on compare les résultats.",
        f"les scientifiques étudient {sujet} avec patience et méthode.",
        f"ce que nous savons sur {sujet} vient de longues années d'observation.",
        f"chaque découverte sur {sujet} pose de nouvelles questions.",
        f"apprendre {sujet} demande du temps, des exemples et de la pratique.",
    ]
    return rng.choice(modeles)


def phrase_dialogue(rng: random.Random) -> str:
    question, reponse = rng.choice(DIALOGUES)
    return f"{question} {reponse}"


def construire(nombre_phrases: int = 4000, graine: int = 1234) -> str:
    rng = random.Random(graine)
    generateurs = [phrase_action] * 6 + [phrase_animal, phrase_science,
                                         phrase_dialogue]
    phrases: set[str] = set()
    while len(phrases) < nombre_phrases:
        phrases.add(rng.choice(generateurs)(rng))
    liste = sorted(phrases)
    rng.shuffle(liste)
    base = (RACINE / "data" / "corpus_base.txt").read_text(encoding="utf-8")
    # Le texte de base est répété pour garder son style conversationnel.
    return base + "\n" + "\n".join(liste) + "\n" + base


if __name__ == "__main__":
    texte = construire()
    sortie = RACINE / "data" / "corpus.txt"
    sortie.write_text(texte, encoding="utf-8")
    print(f"corpus écrit : {len(texte)} caractères, "
          f"vocabulaire : {len(set(texte.lower()))} caractères distincts")
