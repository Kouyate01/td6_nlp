# 📚 Récapitulatif TD8 - RAG sur les Films

## ✅ Ce qui a été fait

### 1. Configuration du projet
- ✅ Correction des chemins vers `td8/` au lieu de `data/raw/movies/`
- ✅ Ajout des dépendances manquantes dans `pyproject.toml`
- ✅ Configuration de `.gitignore` pour MLflow et les caches

### 2. Amélioration du code RAG
- ✅ Ajout de paramètres configurables :
  - `chunk_size` : Taille des chunks
  - `chunk_overlap` : Chevauchement entre chunks
  - `top_k` : Nombre de chunks à récupérer
  - `embedding_model` : Modèle d'embedding à utiliser
- ✅ Implémentation de l'overlap dans la fonction `chunk_markdown()`

### 3. Scripts créés

#### Scripts principaux
- **`quick_test.py`** : Test rapide de l'installation
- **`test_rag.py`** : Évaluation simple du RAG
- **`experiments.py`** : Test de plusieurs configurations
- **`compare_results.py`** : Comparaison des résultats MLflow
- **`debug_chunks.py`** : Outil de debug et visualisation

#### Documentation
- **`README_TD8.md`** : Guide complet du TD
- **`GUIDE_TD.md`** : Guide détaillé étape par étape
- **`COMMANDES_UTILES.md`** : Référence des commandes
- **`AMELIORATIONS_AVANCEES.md`** : Idées d'amélioration avancées
- **`RESULTATS_EXPERIMENTATION.md`** : Template pour documenter les résultats
- **`RECAP_TD8.md`** : Ce fichier

## 🚀 Pour démarrer

### Étape 1 : Installation
```bash
uv sync
```

### Étape 2 : Configuration
1. Créer un compte sur [Groq Console](https://console.groq.com/)
2. Générer une clé API
3. Modifier `config.yml` :
```yaml
groq_key: gsk_votre_cle_ici
```

### Étape 3 : Test rapide
```bash
python quick_test.py
```

### Étape 4 : Première évaluation
```bash
python test_rag.py
```

### Étape 5 : Visualiser les résultats
```bash
mlflow ui
# Ouvrir http://localhost:5000
```

## 📊 Structure du projet

```
.
├── td8/                          # Données du TD
│   ├── wiki/                     # Pages Wikipedia
│   └── questions.csv             # Questions de test
│
├── src_rag/                      # Code du RAG
│   ├── models.py                 # Classe RAG (MODIFIÉ)
│   └── evaluate.py               # Évaluation (MODIFIÉ)
│
├── Scripts de test
│   ├── quick_test.py             # Test rapide (NOUVEAU)
│   ├── test_rag.py               # Test simple (NOUVEAU)
│   ├── experiments.py            # Tests multiples (NOUVEAU)
│   ├── compare_results.py        # Comparaison (NOUVEAU)
│   └── debug_chunks.py           # Debug (NOUVEAU)
│
├── Documentation
│   ├── README_TD8.md             # Guide principal (NOUVEAU)
│   ├── GUIDE_TD.md               # Guide détaillé (NOUVEAU)
│   ├── COMMANDES_UTILES.md       # Référence (NOUVEAU)
│   ├── AMELIORATIONS_AVANCEES.md # Améliorations (NOUVEAU)
│   ├── RESULTATS_EXPERIMENTATION.md # Template résultats (NOUVEAU)
│   └── RECAP_TD8.md              # Ce fichier (NOUVEAU)
│
└── Configuration
    ├── config.yml                # Config API (À MODIFIER)
    ├── pyproject.toml            # Dépendances (MODIFIÉ)
    └── .gitignore                # Git ignore (MODIFIÉ)
```

## 🎯 Objectifs du TD

### Objectif principal
Optimiser le MRR (Mean Reciprocal Rank) du système RAG en testant différentes configurations.

### Paramètres à optimiser

1. **`chunk_size`** (256, 384, 512, 768, 1024)
   - Impact sur la précision vs contexte

2. **`chunk_overlap`** (0, 50, 100, 128)
   - Évite de couper les informations

3. **`top_k`** (3, 5, 7, 10)
   - Nombre de chunks récupérés

4. **`embedding_model`**
   - BAAI/bge-base-en-v1.5 (défaut)
   - BAAI/bge-large-en-v1.5 (plus précis)
   - BAAI/bge-small-en-v1.5 (plus rapide)

### Améliorations avancées (optionnel)
- Small2Big retrieval
- Reranking
- Hybrid search (BM25 + sémantique)
- Query expansion
- Filtrage par film
- Chunking intelligent

## 📈 Workflow de travail

### En solo
1. Tester différentes configurations
2. Noter les résultats dans MLflow
3. Documenter dans `RESULTATS_EXPERIMENTATION.md`
4. Itérer pour améliorer

### En groupe
1. Former un groupe de 4-8 personnes
2. Se répartir les paramètres à optimiser
3. Créer des branches Git pour chaque expérimentation
4. Partager les résultats via MLflow
5. Intégrer les meilleures configurations
6. Itérer ensemble

## 🔧 Commandes essentielles

```bash
# Test rapide
python quick_test.py

# Évaluation simple
python test_rag.py

# Expérimentations multiples
python experiments.py

# Comparer les résultats
python compare_results.py

# Debug des chunks
python debug_chunks.py

# Lancer MLflow
mlflow ui
```

## 📊 Métriques

### MRR (Mean Reciprocal Rank)
- Mesure la qualité de la récupération
- Score entre 0 et 1
- Formule : `moyenne(1/rang)` où rang = position du bon chunk
- **Objectif** : Maximiser le MRR

### Nombre de chunks
- Indicateur de la granularité
- Plus de chunks = recherche plus fine mais plus lente

## 💡 Conseils

### Pour bien démarrer
1. Commencez par la configuration de base
2. Testez une modification à la fois
3. Documentez vos résultats
4. Utilisez MLflow pour comparer

### Pour optimiser
1. Testez d'abord les paramètres simples (chunk_size, top_k)
2. Puis ajoutez l'overlap
3. Enfin, testez différents modèles d'embedding
4. Combinez les meilleures configurations

### Pour aller plus loin
1. Implémentez le filtrage par film (facile, gros impact)
2. Ajoutez le reranking (moyen, bon impact)
3. Testez Small2Big ou Hybrid search (avancé)

## 🐛 Problèmes courants

### "groq_key not found"
→ Configurez votre clé API dans `config.yml`

### "No module named 'FlagEmbedding'"
→ Lancez `uv sync`

### "No such file or directory: 'td8/wiki'"
→ Vérifiez que vous êtes dans le bon répertoire

### MLflow ne démarre pas
→ Le port 5000 est peut-être utilisé, essayez `mlflow ui --port 5001`

## 📚 Ressources

- [Documentation Groq](https://console.groq.com/docs)
- [MLflow Docs](https://mlflow.org/docs/latest/index.html)
- [BGE Embeddings](https://huggingface.co/BAAI/bge-base-en-v1.5)
- [Rank BM25](https://github.com/dorianbrown/rank_bm25)

## ✅ Checklist de progression

### Configuration (obligatoire)
- [ ] Dépendances installées
- [ ] Clé API Groq configurée
- [ ] Test rapide réussi
- [ ] Première évaluation lancée
- [ ] MLflow accessible

### Optimisation de base (obligatoire)
- [ ] Testé différentes valeurs de `chunk_size`
- [ ] Testé différentes valeurs de `chunk_overlap`
- [ ] Testé différentes valeurs de `top_k`
- [ ] Résultats documentés
- [ ] Meilleure configuration identifiée

### Travail en groupe (recommandé)
- [ ] Groupe formé
- [ ] Tâches réparties
- [ ] Branches Git créées
- [ ] Résultats partagés
- [ ] Configurations intégrées

### Améliorations avancées (optionnel)
- [ ] Filtrage par film implémenté
- [ ] Reranking testé
- [ ] Small2Big ou Hybrid search implémenté
- [ ] Query expansion testée
- [ ] Chunking intelligent implémenté

## 🎓 Livrables attendus

1. **Code** : Modifications dans `src_rag/models.py` et scripts de test
2. **Résultats** : Expérimentations dans MLflow
3. **Documentation** : `RESULTATS_EXPERIMENTATION.md` complété
4. **Présentation** : Explication de votre meilleure configuration

## 🏆 Critères d'évaluation

- **MRR obtenu** : Plus c'est élevé, mieux c'est
- **Démarche scientifique** : Tests méthodiques, résultats documentés
- **Travail d'équipe** : Collaboration, partage des résultats
- **Créativité** : Améliorations avancées, idées originales

## 📞 Support

Si vous rencontrez des problèmes :
1. Consultez `COMMANDES_UTILES.md`
2. Utilisez `debug_chunks.py` pour comprendre ce qui se passe
3. Vérifiez les logs MLflow
4. Demandez à votre groupe ou à l'enseignant

---

**Bon travail et amusez-vous bien avec le RAG ! 🚀**
