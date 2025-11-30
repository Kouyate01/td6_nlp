# Guide TD8 - RAG sur les Films

## 📋 Objectif
Développer et optimiser un système RAG (Retrieval-Augmented Generation) pour répondre aux questions sur des films en utilisant les pages Wikipedia.

## 🚀 Étapes à suivre

### Étape 1 : Configuration de l'API Groq ✅

1. Créer un compte sur [Groq](https://console.groq.com/)
2. Générer une clé API
3. Modifier `config.yml` et remplacer `YOUR-GROQ-KEY` par votre clé

```yaml
groq_key: gsk_votre_cle_ici

mlflow_experiment: "/RAG_Movies"
```

### Étape 2 : Installation des dépendances

```bash
# Installer les dépendances
uv sync
```

### Étape 3 : Tester le RAG de base

```bash
# Lancer l'évaluation
python test_rag.py
```

Cela va :
- Charger les fichiers Wikipedia des films
- Évaluer la qualité de récupération (MRR - Mean Reciprocal Rank)
- Pousser les résultats sur MLflow

### Étape 4 : Visualiser les résultats

```bash
# Lancer l'interface MLflow
mlflow ui
```

Puis ouvrir http://localhost:5000 dans votre navigateur.

## 🎯 Paramètres à optimiser

### 1. Taille des chunks (`chunk_size`)
- **Actuel** : 512 tokens
- **À tester** : 256, 384, 512, 768, 1024
- **Impact** : Plus petit = plus précis mais contexte limité, Plus grand = plus de contexte mais moins précis

### 2. Overlap entre chunks
- **À implémenter** dans `models.py`
- Permet de ne pas couper les informations importantes
- **À tester** : 0, 50, 100, 128 tokens

### 3. Small2Big retrieval
- **Concept** : Récupérer des petits chunks pour la recherche, mais retourner des chunks plus grands pour le contexte
- **À implémenter** dans `models.py`

### 4. Modèle d'embedding
- **Actuel** : `BAAI/bge-base-en-v1.5`
- **Alternatives à tester** :
  - `BAAI/bge-large-en-v1.5` (plus précis mais plus lent)
  - `sentence-transformers/all-MiniLM-L6-v2` (plus rapide)
  - `intfloat/e5-large-v2`

### 5. Nombre de chunks récupérés
- **Actuel** : 5 chunks (top-5)
- **À tester** : 3, 5, 7, 10

## 📊 Métriques

### MRR (Mean Reciprocal Rank)
- Mesure la qualité de la récupération
- Score entre 0 et 1
- Plus élevé = meilleur

### Reply Accuracy
- Mesure la qualité des réponses générées
- Basé sur la similarité sémantique avec la réponse attendue

## 💡 Idées d'amélioration

1. **Chunking intelligent** : Découper par sections markdown plutôt que par tokens fixes
2. **Reranking** : Utiliser un modèle de reranking après la récupération initiale
3. **Query expansion** : Reformuler la question pour améliorer la recherche
4. **Hybrid search** : Combiner recherche sémantique et BM25
5. **Filtrage par film** : Identifier le film dans la question et filtrer les chunks

## 🔧 Structure du code

```
src_rag/
├── models.py       # Classe RAG principale
└── evaluate.py     # Scripts d'évaluation

td8/
├── wiki/           # Pages Wikipedia des films
└── questions.csv   # Questions de test
```

## 📝 Workflow de travail en groupe

1. Chaque membre choisit un paramètre à optimiser
2. Créer une branche Git pour vos expérimentations
3. Tester différentes valeurs et noter les résultats dans MLflow
4. Partager les meilleures configurations avec le groupe
5. Intégrer les améliorations dans la branche principale
6. Itérer pour améliorer le MRR

## 🎓 Bon travail !
