# 🛠️ Commandes Utiles - TD8 RAG

## 📦 Installation et Configuration

```bash
# Installer les dépendances
uv sync

# Vérifier l'installation
python quick_test.py
```

## 🧪 Tests et Évaluation

```bash
# Test rapide de l'installation
python quick_test.py

# Lancer une évaluation simple
python test_rag.py

# Lancer plusieurs expérimentations
python experiments.py

# Comparer les résultats
python compare_results.py
```

## 📊 MLflow

```bash
# Démarrer l'interface MLflow
mlflow ui

# Démarrer sur un port spécifique
mlflow ui --port 5001

# Ouvrir dans le navigateur
# http://localhost:5000
```

## 🔧 Modification des paramètres

### Dans test_rag.py

```python
config = {
    "model": {
        "chunk_size": 512,      # Taille des chunks en tokens
        "chunk_overlap": 100,   # Chevauchement entre chunks
        "top_k": 5,            # Nombre de chunks à récupérer
        "embedding_model": "BAAI/bge-base-en-v1.5"  # Modèle d'embedding
    }
}
```

### Valeurs recommandées à tester

**chunk_size** :
- 256 : Petits chunks, très précis
- 384 : Bon compromis
- 512 : Valeur par défaut
- 768 : Plus de contexte
- 1024 : Grands chunks

**chunk_overlap** :
- 0 : Pas de chevauchement
- 50 : Léger chevauchement
- 100 : Chevauchement moyen
- 128 : Fort chevauchement

**top_k** :
- 3 : Peu de contexte, rapide
- 5 : Valeur par défaut
- 7 : Plus de contexte
- 10 : Beaucoup de contexte

## 🐍 Python interactif

```python
# Lancer Python
python

# Importer et tester le RAG
from src_rag.models import RAG
from pathlib import Path

# Créer une instance
rag = RAG(chunk_size=512, chunk_overlap=0, top_k=5)

# Charger un fichier
rag.load_files([Path("td8/wiki/Inception.md")])

# Voir les chunks
chunks = rag.get_chunks()
print(f"Nombre de chunks : {len(chunks)}")
print(f"Premier chunk : {chunks[0][:200]}")

# Tester une recherche
context = rag._get_context("Who directed Inception?")
print(f"Chunks récupérés : {len(context)}")
for i, chunk in enumerate(context, 1):
    print(f"\nChunk {i}:")
    print(chunk[:150])
```

## 📁 Structure des fichiers

```bash
# Lister les fichiers wiki
ls td8/wiki/

# Voir le contenu d'un fichier
cat td8/wiki/Inception.md

# Compter les lignes
wc -l td8/wiki/*.md

# Chercher un mot dans les fichiers
grep -r "Christopher Nolan" td8/wiki/
```

## 🔍 Debugging

```bash
# Vérifier les imports Python
python -c "from src_rag import models, evaluate; print('OK')"

# Vérifier la configuration
python -c "import yaml; print(yaml.safe_load(open('config.yml')))"

# Tester l'API Groq
python -c "import openai; import yaml; conf = yaml.safe_load(open('config.yml')); client = openai.OpenAI(base_url='https://api.groq.com/openai/v1', api_key=conf['groq_key']); print('API OK')"
```

## 📊 Analyse des résultats

```python
# Dans Python
import mlflow
import pandas as pd

# Récupérer les runs
mlflow.set_experiment("RAG_Movies_clean")
runs = mlflow.search_runs()

# Afficher les meilleurs MRR
print(runs[['metrics.mrr', 'params.model']].sort_values('metrics.mrr', ascending=False).head(10))

# Statistiques
print(f"MRR moyen : {runs['metrics.mrr'].mean():.4f}")
print(f"Meilleur MRR : {runs['metrics.mrr'].max():.4f}")
```

## 🔄 Git (Travail en équipe)

```bash
# Créer une branche pour votre expérimentation
git checkout -b experiment/votre-nom-experience

# Voir les modifications
git status
git diff

# Commiter vos changements
git add .
git commit -m "Description de votre expérimentation"

# Pousser votre branche
git push origin experiment/votre-nom-experience

# Revenir sur la branche principale
git checkout main

# Récupérer les changements des autres
git pull origin main

# Fusionner une branche
git merge experiment/votre-nom-experience
```

## 🧹 Nettoyage

```bash
# Supprimer les fichiers de cache Python
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Supprimer les runs MLflow (ATTENTION : perte de données)
rm -rf mlruns/
rm -rf mlartifacts/

# Réinstaller les dépendances
rm -rf .venv/
uv sync
```

## 💡 Astuces

### Accélérer les tests

```python
# Tester sur un sous-ensemble de questions
from src_rag import evaluate
import pandas as pd

# Charger seulement 10 questions
df_small = pd.read_csv("td8/questions.csv", sep=";").head(10)

# Modifier temporairement dans evaluate.py
# DF = df_small
```

### Sauvegarder une bonne configuration

```bash
# Copier votre meilleure config
cp test_rag.py test_rag_best.py

# Ajouter un commentaire avec le MRR obtenu
echo "# MRR: 0.85" >> test_rag_best.py
```

### Automatiser les tests

```bash
# Créer un script batch pour tester plusieurs configs
for size in 256 384 512 768; do
    echo "Testing chunk_size=$size"
    # Modifier test_rag.py avec sed ou un script Python
    python test_rag.py
done
```

## 📚 Ressources

- [Documentation MLflow](https://mlflow.org/docs/latest/index.html)
- [Groq API Docs](https://console.groq.com/docs)
- [BGE Embeddings](https://huggingface.co/BAAI/bge-base-en-v1.5)
- [Guide complet](GUIDE_TD.md)
- [README du TD](README_TD8.md)

## ❓ Problèmes fréquents

### "ModuleNotFoundError: No module named 'FlagEmbedding'"
```bash
uv sync
```

### "groq_key not found"
Éditez `config.yml` et ajoutez votre clé API Groq

### "Port 5000 already in use"
```bash
mlflow ui --port 5001
```

### "No such file or directory: 'td8/wiki'"
Vérifiez que vous êtes dans le bon répertoire :
```bash
pwd
ls td8/
```

### Les résultats ne s'affichent pas dans MLflow
Vérifiez que l'expérimentation s'est bien lancée :
```bash
ls mlruns/
```
