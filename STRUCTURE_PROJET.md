# 📁 Structure du Projet - TD8 RAG

## Vue d'ensemble

```
nlp_esgi/
│
├── 📂 td8/                          # Données du TD
│   ├── 📂 wiki/                     # Pages Wikipedia des films
│   │   ├── Inception.md
│   │   ├── The Dark Knight.md
│   │   ├── Deadpool.md
│   │   ├── Fight Club.md
│   │   └── Pulp Fiction.md
│   └── questions.csv                # Questions de test (80 questions)
│
├── 📂 src_rag/                      # Code du système RAG
│   ├── models.py                    # Classe RAG principale ⭐
│   └── evaluate.py                  # Scripts d'évaluation ⭐
│
├── 📂 scripts/                      # Scripts utilitaires
│   ├── setup.bat
│   └── setup.sh
│
├── 📂 notebooks/                    # Notebooks Jupyter
│   ├── RAG.ipynb
│   └── TD2_transfer_learning.ipynb
│
├── 📂 src/                          # Autres sources
│   ├── data.py
│   ├── feature.py
│   ├── llm_call.py
│   ├── main.py
│   └── models.py
│
├── 🧪 Scripts de test (NOUVEAUX)
│   ├── check_setup.py               # Vérification complète ⭐
│   ├── quick_test.py                # Test rapide
│   ├── test_rag.py                  # Test simple
│   ├── experiments.py               # Tests multiples
│   ├── compare_results.py           # Comparaison des résultats
│   └── debug_chunks.py              # Debug et visualisation
│
├── 📚 Documentation (NOUVELLE)
│   ├── START_HERE.md                # Point de départ ⭐⭐⭐
│   ├── INSTALLATION.md              # Guide d'installation
│   ├── README_TD8.md                # Guide complet du TD
│   ├── GUIDE_TD.md                  # Guide étape par étape
│   ├── COMMANDES_UTILES.md          # Référence des commandes
│   ├── AMELIORATIONS_AVANCEES.md    # Idées avancées
│   ├── RESULTATS_EXPERIMENTATION.md # Template de résultats
│   ├── RECAP_TD8.md                 # Récapitulatif
│   └── STRUCTURE_PROJET.md          # Ce fichier
│
├── ⚙️ Configuration
│   ├── config.yml                   # Configuration API ⭐
│   ├── config.yml.example           # Exemple de config
│   ├── pyproject.toml               # Dépendances Python
│   ├── uv.lock                      # Lock des dépendances
│   └── .gitignore                   # Fichiers à ignorer
│
└── 📄 Autres
    └── README.md                    # README principal
```

## 🎯 Fichiers clés à connaître

### Pour démarrer
1. **START_HERE.md** - Commencez ici ! 🚀
2. **INSTALLATION.md** - Si vous avez des problèmes d'installation
3. **config.yml** - À configurer avec votre clé API Groq

### Pour coder
1. **src_rag/models.py** - Classe RAG à optimiser
2. **src_rag/evaluate.py** - Scripts d'évaluation
3. **test_rag.py** - Pour tester vos modifications

### Pour comprendre
1. **README_TD8.md** - Guide complet
2. **GUIDE_TD.md** - Étapes détaillées
3. **AMELIORATIONS_AVANCEES.md** - Pour aller plus loin

### Pour débugger
1. **check_setup.py** - Vérifier l'installation
2. **quick_test.py** - Test rapide
3. **debug_chunks.py** - Visualiser les chunks

## 📊 Flux de travail

```
1. Installation
   └─> check_setup.py
       └─> Si OK, continuer
       └─> Si KO, voir INSTALLATION.md

2. Configuration
   └─> Éditer config.yml
       └─> Ajouter clé API Groq

3. Test initial
   └─> quick_test.py
       └─> Vérifier que tout fonctionne

4. Première évaluation
   └─> test_rag.py
       └─> Obtenir le MRR de base

5. Visualisation
   └─> mlflow ui
       └─> Voir les résultats

6. Optimisation
   └─> Modifier src_rag/models.py
   └─> Ou modifier test_rag.py (paramètres)
   └─> Relancer test_rag.py
   └─> Comparer avec compare_results.py

7. Expérimentation
   └─> experiments.py
       └─> Tester plusieurs configs

8. Debug
   └─> debug_chunks.py
       └─> Comprendre les chunks
```

## 🗂️ Organisation des données

### Entrées
```
td8/
├── wiki/                    # 5 fichiers markdown
│   ├── Inception.md         # ~50 KB
│   ├── The Dark Knight.md   # ~60 KB
│   ├── Deadpool.md          # ~40 KB
│   ├── Fight Club.md        # ~45 KB
│   └── Pulp Fiction.md      # ~55 KB
│
└── questions.csv            # 80 questions
    ├── question             # La question
    ├── expected_reply       # Réponse attendue
    └── text_answering       # Texte source
```

### Sorties
```
mlruns/                      # Résultats MLflow
├── 0/                       # Expérience par défaut
└── [experiment_id]/         # Votre expérience
    └── [run_id]/            # Chaque run
        ├── metrics/         # MRR, nb_chunks, etc.
        ├── params/          # Configuration testée
        └── artifacts/       # Résultats détaillés
```

## 🔧 Fichiers modifiables

### À modifier obligatoirement
- ✅ **config.yml** - Ajouter votre clé API

### À modifier pour optimiser
- ✅ **test_rag.py** - Changer les paramètres
- ✅ **src_rag/models.py** - Améliorer le RAG

### À modifier pour documenter
- ✅ **RESULTATS_EXPERIMENTATION.md** - Noter vos résultats

### À NE PAS modifier
- ❌ **td8/** - Données du TD
- ❌ **src_rag/evaluate.py** - Sauf si amélioration avancée
- ❌ **pyproject.toml** - Sauf si nouvelle dépendance

## 📦 Dépendances

### Principales
```
mlflow          # Suivi des expérimentations
FlagEmbedding   # Modèles d'embedding
openai          # Client API Groq
pandas          # Manipulation de données
scikit-learn    # Métriques
```

### Secondaires
```
sentence-transformers  # Embeddings
tiktoken              # Tokenization
pyyaml                # Configuration
tqdm                  # Barres de progression
torch                 # Deep learning
```

## 🎨 Convention de nommage

### Fichiers
- **MAJUSCULES.md** - Documentation importante
- **minuscules.py** - Scripts Python
- **snake_case.py** - Modules Python

### Variables (dans le code)
- **snake_case** - Variables et fonctions
- **PascalCase** - Classes
- **UPPER_CASE** - Constantes

### Branches Git (recommandé)
- **main** - Branche principale
- **experiment/nom** - Expérimentations
- **feature/nom** - Nouvelles fonctionnalités
- **fix/nom** - Corrections de bugs

## 📈 Taille des fichiers

```
Documentation    : ~100 KB total
Scripts Python   : ~50 KB total
Données (wiki)   : ~250 KB total
Code source      : ~30 KB total
```

## 🔍 Recherche rapide

### "Je veux..."
- **Démarrer** → START_HERE.md
- **Installer** → INSTALLATION.md
- **Comprendre** → README_TD8.md
- **Coder** → src_rag/models.py
- **Tester** → test_rag.py
- **Débugger** → debug_chunks.py
- **Comparer** → compare_results.py
- **Améliorer** → AMELIORATIONS_AVANCEES.md
- **Documenter** → RESULTATS_EXPERIMENTATION.md

### "J'ai un problème avec..."
- **Installation** → INSTALLATION.md
- **Configuration** → START_HERE.md
- **Imports** → check_setup.py
- **API Groq** → config.yml
- **Chunks** → debug_chunks.py
- **Résultats** → compare_results.py
- **Commandes** → COMMANDES_UTILES.md

## 🎓 Pour aller plus loin

### Fichiers à créer (optionnel)
```
src_rag/
├── reranker.py          # Reranking des résultats
├── hybrid_search.py     # Recherche hybride
├── query_expansion.py   # Expansion de requêtes
└── advanced_chunking.py # Chunking avancé
```

### Documentation à créer (optionnel)
```
docs/
├── architecture.md      # Architecture du système
├── benchmarks.md        # Résultats de benchmarks
└── lessons_learned.md   # Leçons apprises
```

## 💡 Conseils d'organisation

### Pour travailler seul
1. Créez une branche par expérimentation
2. Documentez dans RESULTATS_EXPERIMENTATION.md
3. Commitez régulièrement

### Pour travailler en groupe
1. Utilisez des branches séparées
2. Partagez via MLflow
3. Faites des Pull Requests
4. Revue de code entre membres

### Pour présenter
1. Préparez des graphiques depuis MLflow
2. Documentez vos meilleures configs
3. Expliquez votre démarche
4. Montrez le code modifié

---

**Bonne exploration du projet ! 🚀**
