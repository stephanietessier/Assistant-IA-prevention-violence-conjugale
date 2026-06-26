# Assistant IA de prévention des violences conjugales 🛡️💜

Projet **AI for Good** avec données imaginées, prêt pour **GitHub** et **Google Colab**.

## Objectif

Créer une démonstration éducative d'un assistant IA capable de classifier des messages fictifs liés à la violence conjugale et de répondre avec prudence.

Intentions détectées :

- `general_support` : besoin de soutien général ;
- `emotional_abuse` : violence psychologique ;
- `physical_danger` : danger physique ;
- `coercive_control` : contrôle coercitif ;
- `financial_abuse` : violence économique ;
- `digital_safety` : sécurité numérique ;
- `emergency_help` : urgence immédiate ;
- `resource_request` : demande de ressources.

> ⚠️ Projet pédagogique uniquement. Il ne remplace pas les services d'urgence, les intervenantes spécialisées, les lignes d'aide, les refuges ou les conseils juridiques.

## Principe de sécurité

L'assistant ne donne pas d'instructions risquées comme :
- confronter l'agresseur ;
- quitter immédiatement sans plan ;
- effacer des preuves sans réfléchir ;
- faire une action qui pourrait augmenter le danger.

Il répond avec :
- validation émotionnelle ;
- encouragement à contacter une ressource locale ;
- orientation vers les urgences en cas de danger immédiat ;
- conseils généraux de sécurité numérique non offensifs ;
- prudence sur la confidentialité.

## Structure

```text
domestic_violence_prevention_ai_assistant/
├── data/
│   └── dv_support_fake_dataset.csv
├── notebooks/
│   └── dv_prevention_ai_assistant_colab.ipynb
├── outputs/
├── src/
│   ├── generate_fake_data.py
│   ├── train_intent_model.py
│   ├── safety_responses.py
│   ├── assistant_demo.py
│   └── utils.py
├── requirements.txt
├── README.md
└── .github/workflows/python-check.yml
```

## Installation

```bash
pip install -r requirements.txt
```

## Exécution locale

```bash
python src/generate_fake_data.py
python src/train_intent_model.py
python src/assistant_demo.py
```

## Google Colab

Ouvre :

```text
notebooks/dv_prevention_ai_assistant_colab.ipynb
```

Puis exécute les cellules.

## Modèle

- TF-IDF
- Logistic Regression
- Classification d'intentions
- Réponses prudentes basées sur des règles

## Limites importantes

Ce projet utilise des données fictives.  
Pour un usage réel, il faudrait :

- spécialistes en violence conjugale ;
- validation éthique ;
- ressources locales vérifiées ;
- gestion de crise ;
- confidentialité forte ;
- supervision humaine ;
- tests rigoureux contre les réponses dangereuses.

## Exemple

Message :

```text
Il m'a frappée et il est encore dans la maison.
```

Réponse :

```text
Cela semble urgent. Si vous êtes en danger immédiat, appelez les services d'urgence locaux dès maintenant si vous pouvez le faire en sécurité.
```

## Licence

MIT
