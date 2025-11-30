# TD8 - RAG sur les Films 🎬

## 📖 Description

Ce TD consiste à développer et optimiser un système RAG (Retrieval-Augmented Generation) pour répondre à des questions sur des films en utilisant les pages Wikipedia comme source de données.

## 🎯 Objectifs

1. Comprendre le fonctionnement d'un système RAG
2. Évaluer la qualité de récupération avec le MRR (Mean Reciprocal Rank)
3. Optimiser les paramètres pour améliorer les performances
4. Travailler en équipe sur des améliorations

## 🚀 Démarrage rapide

### 1. Configuration de l'environnement

```bash
# Installer les dépendances
uv sync
```

### 2. Configuration de l'API Groq

1. Créez un compte sur [Groq Console](https://console.groq.com/)
2. Générez une clé API
3. Modifiez `config.yml` :

```yaml
groq_key: gsk_votre_cle_ici  # Remplacez par votre clé

mlflow_experiment: "/RAG_Movies"
```

### 3. Test rapide

```bash
# Vérifier que tout fonctionne
python quick_test.py
```

### 4. Première évaluation

```bash
# Lancer l'évaluation avec la configuration de base
python test_rag.py
```

### 5. Visualiser les résultats

```bash
# Lancer l'interface MLflow
mlflow ui
```

Ouvrez ensuite http://localhost:5000 dans votre navigateur.

## 📊 Structure du projet

```
.
├── td8/
│   ├── wiki/              # Pages Wikipedia des films
│   │   ├── Inception.md
│   │   ├── The Dark Knight.md
│   │   ├── Deadpool.md
│   │   ├── Fight Club.md
│   │   └── Pulp Fiction.md
│   └── questions.csv      # Questions de test avec réponses attendues
│
├── src_rag/
│   ├── models.py          # Classe RAG principale
│   └── evaluate.py        # Scripts d'évaluation
│
├── config.yml             # Configuration (API key, etc.)
├── test_rag.py           # Script de test simple
├── experiments.py        # Script pour tester plusieurs configs
├── quick_test.py         # Test rapide de l'installation
└── GUIDE_TD.md           # Guide détaillé du TD
```

## 🔧 Paramètres à optimiser

### 1. `chunk_size` (Taille des chunks)
- **Valeur actuelle** : 512 tokens
- **Valeurs à tester** : 256, 384, 512, 768, 1024
- **Impact** : 
  - Plus petit → plus précis mais contexte limité
  - Plus grand → plus de contexte mais moins précis

### 2. `chunk_overlap` (Chevauchement)
- **Valeur actuelle** : 0 tokens
- **Valeurs à tester** : 0, 50, 100, 128
- **Impact** : Évite de couper les informations importantes entre deux chunks

### 3. `top_k` (Nombre de chunks récupérés)
- **Valeur actuelle** : 5
- **Valeurs à tester** : 3, 5, 7, 10
- **Impact** : Plus de chunks = plus de contexte mais plus de bruit

### 4. `embedding_model` (Modèle d'embedding)
- **Valeur actuelle** : `BAAI/bge-base-en-v1.5`
- **Alternatives** :
  - `BAAI/bge-large-en-v1.5` (plus précis, plus lent)
  - `BAAI/bge-small-en-v1.5` (plus rapide, moins précis)

## 🧪 Expérimentation

### Test d'une configuration spécifique

Modifiez `test_rag.py` :

```python
config = {
    "model": {
        "chunk_size": 384,
        "chunk_overlap": 50,
        "top_k": 7,
    }
}
```

### Test de plusieurs configurations

```bash
# Lance une série d'expérimentations
python experiments.py
```

## 📈 Métriques

### MRR (Mean Reciprocal Rank)
- Mesure la qualité de la récupération
- Formule : `MRR = moyenne(1/rang)` où rang est la position du bon chunk
- Score entre 0 et 1 (1 = parfait)
- **Objectif** : Maximiser le MRR

### Reply Accuracy
- Mesure la qualité des réponses générées
- Basé sur la similarité sémantique avec la réponse attendue
- Score entre 0 et 1

## 💡 Idées d'amélioration avancées

1. **Chunking intelligent** : Découper par sections markdown
2. **Reranking** : Réordonner les chunks après récupération
3. **Query expansion** : Reformuler la question
4. **Hybrid search** : Combiner recherche sémantique et BM25
5. **Small2Big** : Chercher avec petits chunks, retourner grands chunks

## 👥 Travail en groupe

1. **Formez des groupes** de 4 à 8 personnes
2. **Répartissez-vous les paramètres** à optimiser
3. **Créez des branches Git** pour vos expérimentations
4. **Partagez vos résultats** via MLflow
5. **Intégrez les meilleures configs** dans la branche principale
6. **Itérez** pour améliorer le MRR

## 📝 Workflow recommandé

```bash
# 1. Créer une branche pour votre expérimentation
git checkout -b experiment/chunk-size-optimization

# 2. Modifier les paramètres dans test_rag.py ou experiments.py

# 3. Lancer les tests
python test_rag.py

# 4. Consulter les résultats dans MLflow
mlflow ui

# 5. Si les résultats sont bons, commit et push
git add .
git commit -m "Optimisation chunk_size: MRR amélioré de X à Y"
git push origin experiment/chunk-size-optimization

# 6. Créer une Pull Request pour partager avec le groupe
```

## 🐛 Dépannage

### Erreur "groq_key not found"
→ Vérifiez que vous avez bien configuré `config.yml` avec votre clé API

### Erreur "No module named 'FlagEmbedding'"
→ Lancez `uv sync` pour installer les dépendances

### MLflow ne démarre pas
→ Vérifiez que le port 5000 n'est pas déjà utilisé

### Les chunks sont vides
→ Vérifiez que les fichiers .md sont bien dans `td8/wiki/`

## 📚 Ressources

- [Documentation Groq](https://console.groq.com/docs)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [BGE Embeddings](https://huggingface.co/BAAI/bge-base-en-v1.5)
- [Guide complet du TD](GUIDE_TD.md)

## ✅ Checklist

- [ ] Clé API Groq configurée
- [ ] Dépendances installées (`uv sync`)
- [ ] Test rapide réussi (`python quick_test.py`)
- [ ] Première évaluation lancée (`python test_rag.py`)
- [ ] MLflow accessible (http://localhost:5000)
- [ ] Groupe formé et tâches réparties
- [ ] Première optimisation testée
- [ ] Résultats partagés avec le groupe

Bon travail ! 🚀
