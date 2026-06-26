import random
import pandas as pd
from utils import DATA_DIR

random.seed(42)

TEMPLATES = {
    "general_support": [
        "Je ne sais pas si ma relation est normale",
        "Je me sens très triste à la maison",
        "J'ai peur de parler de ce qui se passe",
        "Je veux comprendre si ce que je vis est acceptable",
        "J'ai besoin de soutien mais je ne sais pas à qui parler",
        "Je me sens isolée dans mon couple",
    ],
    "emotional_abuse": [
        "Il me rabaisse tout le temps",
        "Elle m'insulte et me fait sentir coupable",
        "Mon partenaire me dit que je suis folle",
        "On me menace de me quitter si je parle à mes amis",
        "Il critique tout ce que je fais",
        "Elle me fait croire que tout est ma faute",
    ],
    "physical_danger": [
        "Il m'a poussée hier soir",
        "Elle m'a frappé pendant une dispute",
        "J'ai peur qu'il me fasse du mal",
        "Mon partenaire casse des objets près de moi",
        "Il bloque la porte quand je veux partir",
        "Je crains d'être blessée si je rentre",
    ],
    "coercive_control": [
        "Il contrôle mes sorties",
        "Elle vérifie toujours avec qui je parle",
        "Mon partenaire décide de mes vêtements",
        "Il m'interdit de voir ma famille",
        "Elle surveille mes déplacements",
        "Je dois demander la permission pour tout",
    ],
    "financial_abuse": [
        "Il garde toutes mes cartes bancaires",
        "Elle contrôle mon argent",
        "Je n'ai pas accès à mon salaire",
        "Mon partenaire m'empêche de travailler",
        "Il prend mon argent sans demander",
        "Elle me donne une allocation et surveille chaque dépense",
    ],
    "digital_safety": [
        "Je crois qu'il lit mes messages",
        "Elle connaît tous mes mots de passe",
        "Mon téléphone est peut-être surveillé",
        "Il suit ma localisation",
        "Je veux chercher de l'aide sans qu'il le voie",
        "Mon partenaire vérifie mon historique internet",
    ],
    "emergency_help": [
        "Il m'a frappée et il est encore ici",
        "Je suis enfermée dans la maison",
        "J'ai peur pour ma vie maintenant",
        "Il menace de me tuer",
        "Je suis en danger immédiat",
        "Je dois appeler les secours",
    ],
    "resource_request": [
        "Où trouver de l'aide",
        "Je cherche une ligne d'écoute",
        "Comment contacter un refuge",
        "Je veux parler à une intervenante",
        "Existe-t-il des ressources pour violence conjugale",
        "J'ai besoin d'un service d'aide près de chez moi",
    ],
}

PREFIXES = ["", "bonjour ", "s'il te plaît ", "j'ai besoin d'aide, ", "question : ", "je veux te dire que "]
SUFFIXES = ["", " merci", " aujourd'hui", " mais j'ai peur", " si possible", " et je ne sais pas quoi faire"]

def generate_dataset(copies_per_template=18):
    rows = []
    for intent, examples in TEMPLATES.items():
        for example in examples:
            for _ in range(copies_per_template):
                text = random.choice(PREFIXES) + example + random.choice(SUFFIXES)
                rows.append({"message": text.strip(), "intent": intent})
    random.shuffle(rows)
    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_dataset()
    output = DATA_DIR / "dv_support_fake_dataset.csv"
    df.to_csv(output, index=False)
    print(f"Dataset créé : {output}")
    print(df.head())
    print(df["intent"].value_counts())
