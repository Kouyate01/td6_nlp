# 📑 Index - TD8 RAG sur les Films

## 🚀 Démarrage rapide

| Étape | Fichier | Description |
|-------|---------|-------------|
| 1 | [START_HERE.md](START_HERE.md) | **Commencez ici !** Guide de démarrage en 5 min |
| 2 | [INSTALLATION.md](INSTALLATION.md) | Installation de uv et des dépendances |
| 3 | `check_setup.py` | Vérifier que tout est prêt |
| 4 | `test_rag.py` | Lancer votre première évaluation |
| 5 | `mlflow ui` | Visualiser les résultats |

## 📚 Documentation complète

### Guides principaux
- **[START_HERE.md](START_HERE.md)** - Point de départ (5 min) ⭐⭐⭐
- **[README_TD8.md](README_TD8.md)** - Guide complet du TD (15 min) ⭐⭐
- **[GUIDE_TD.md](GUIDE_TD.md)** - Guide étape par étape (10 min) ⭐⭐
- **[RECAP_TD8.md](RECAP_TD8.md)** - Récapitulatif du projet (5 min) ⭐

### Guides techniques
- **[INSTALLATION.md](INSTALLATION.md)** - Installation détaillée
- **[COMMANDES_UTILES.md](COMMANDES_UTILES.md)** - Référence des commandes
- **[STRUCTURE_PROJET.md](STRUCTURE_PROJET.md)** - Organisation des fichiers
- **[INDEX.md](INDEX.md)** - Ce fichier

### Guides avancés
- **[AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md)** - Idées d'amélioration
- **[RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md)** - Template de résultats

## 🧪 Scripts disponibles

### Scripts de test
| Script | Usage | Description |
|--------|-------|-------------|
| `check_setup.py` | Vérification | Vérifie l'installation complète ⭐ |
| `quick_test.py` | Test rapide | Teste que tout fonctionne (30 sec) |
| `test_rag.py` | Évaluation | Évalue une configuration (2-3 min) |
| `experiments.py` | Batch | Teste plusieurs configs (10-20 min) |
| `compare_results.py` | Analyse | Compare tous les résultats |
| `debug_chunks.py` | Debug | Visualise les chunks créés |

### Comment les utiliser ?

```bash
# 1. Vérifier l'installation
python check_setup.py

# 2. Test rapide
python quick_test.py

# 3. Première évaluation
python test_rag.py

# 4. Comparer les résultats
python compare_results.py

# 5. Debug si nécessaire
python debug_chunks.py
```

## 📂 Code source

### Fichiers principaux
| Fichier | Description | À modifier ? |
|---------|-------------|--------------|
| `src_rag/models.py` | Classe RAG principale | ✅ Oui (pour optimiser) |
| `src_rag/evaluate.py` | Scripts d'évaluation | ⚠️ Rarement |
| `config.yml` | Configuration API | ✅ Oui (clé API) |

### Fichiers de données
| Fichier | Description | Taille |
|---------|-------------|--------|
| `td8/wiki/*.md` | Pages Wikipedia (5 films) | ~250 KB |
| `td8/questions.csv` | Questions de test (80) | ~20 KB |

## 🎯 Par objectif

### "Je veux comprendre le TD"
1. [START_HERE.md](START_HERE.md) - Vue d'ensemble
2. [README_TD8.md](README_TD8.md) - Détails complets
3. [GUIDE_TD.md](GUIDE_TD.md) - Étapes à suivre

### "Je veux installer le projet"
1. [INSTALLATION.md](INSTALLATION.md) - Guide d'installation
2. `check_setup.py` - Vérifier l'installation
3. [COMMANDES_UTILES.md](COMMANDES_UTILES.md) - Commandes de base

### "Je veux optimiser le RAG"
1. `test_rag.py` - Tester une config
2. `src_rag/models.py` - Modifier le code
3. [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md) - Idées avancées
4. [RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md) - Documenter

### "Je veux débugger"
1. `check_setup.py` - Vérifier l'installation
2. `debug_chunks.py` - Visualiser les chunks
3. [COMMANDES_UTILES.md](COMMANDES_UTILES.md) - Commandes de debug

### "Je veux travailler en groupe"
1. [README_TD8.md](README_TD8.md) - Section "Travail en groupe"
2. [GUIDE_TD.md](GUIDE_TD.md) - Workflow recommandé
3. `compare_results.py` - Comparer les résultats

## 🔍 Par problème

### Problèmes d'installation
- **"uv not found"** → [INSTALLATION.md](INSTALLATION.md) - Section "uv"
- **"Python version"** → [INSTALLATION.md](INSTALLATION.md) - Section "Python"
- **"Module not found"** → `uv sync` puis `check_setup.py`

### Problèmes de configuration
- **"groq_key not found"** → `config.yml` - Ajouter votre clé
- **"API error"** → [START_HERE.md](START_HERE.md) - Section "Configuration"
- **"Files not found"** → [STRUCTURE_PROJET.md](STRUCTURE_PROJET.md) - Vérifier les chemins

### Problèmes de résultats
- **"MRR trop bas"** → [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md)
- **"Chunks vides"** → `debug_chunks.py`
- **"Pas de résultats MLflow"** → `mlflow ui` puis http://localhost:5000

## 📊 Par niveau

### Débutant (Obligatoire)
1. ✅ [START_HERE.md](START_HERE.md) - Démarrage
2. ✅ [INSTALLATION.md](INSTALLATION.md) - Installation
3. ✅ `check_setup.py` - Vérification
4. ✅ `test_rag.py` - Premier test
5. ✅ [COMMANDES_UTILES.md](COMMANDES_UTILES.md) - Commandes de base

### Intermédiaire (Recommandé)
1. ✅ [README_TD8.md](README_TD8.md) - Guide complet
2. ✅ `experiments.py` - Tests multiples
3. ✅ `compare_results.py` - Comparaison
4. ✅ [RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md) - Documentation
5. ✅ Modifier `src_rag/models.py` - Optimisation

### Avancé (Optionnel)
1. ✅ [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md) - Idées avancées
2. ✅ Implémenter Small2Big, Reranking, etc.
3. ✅ Créer de nouveaux scripts
4. ✅ Contribuer au projet

## 🎓 Par rôle dans le groupe

### Chef de projet
- [README_TD8.md](README_TD8.md) - Vue d'ensemble
- [RECAP_TD8.md](RECAP_TD8.md) - Récapitulatif
- `compare_results.py` - Suivi des résultats

### Développeur
- `src_rag/models.py` - Code à modifier
- [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md) - Idées
- `debug_chunks.py` - Debug

### Testeur
- `test_rag.py` - Tests simples
- `experiments.py` - Tests multiples
- [COMMANDES_UTILES.md](COMMANDES_UTILES.md) - Commandes

### Documentaliste
- [RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md) - Résultats
- `compare_results.py` - Analyse
- MLflow UI - Visualisation

## 📈 Progression recommandée

### Jour 1 : Installation et découverte
- [ ] Lire [START_HERE.md](START_HERE.md)
- [ ] Installer avec [INSTALLATION.md](INSTALLATION.md)
- [ ] Vérifier avec `check_setup.py`
- [ ] Premier test avec `test_rag.py`
- [ ] Explorer MLflow UI

### Jour 2 : Optimisation de base
- [ ] Lire [README_TD8.md](README_TD8.md)
- [ ] Tester différents `chunk_size`
- [ ] Tester différents `chunk_overlap`
- [ ] Tester différents `top_k`
- [ ] Documenter dans [RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md)

### Jour 3 : Optimisation avancée
- [ ] Lire [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md)
- [ ] Implémenter une amélioration
- [ ] Tester avec `experiments.py`
- [ ] Comparer avec `compare_results.py`
- [ ] Préparer la présentation

## 🔗 Liens externes

### Documentation officielle
- [Groq Console](https://console.groq.com/) - API Groq
- [MLflow Docs](https://mlflow.org/docs/latest/index.html) - MLflow
- [BGE Embeddings](https://huggingface.co/BAAI/bge-base-en-v1.5) - Modèles

### Ressources utiles
- [uv Documentation](https://github.com/astral-sh/uv) - Gestionnaire de paquets
- [Python Docs](https://docs.python.org/3/) - Python
- [Git Guide](https://git-scm.com/doc) - Git

## 💡 Astuces de navigation

### Dans VS Code
- `Ctrl+P` : Rechercher un fichier
- `Ctrl+Shift+F` : Rechercher dans tous les fichiers
- `Ctrl+Click` : Suivre un lien

### Dans le terminal
```bash
# Lister tous les fichiers markdown
ls *.md

# Chercher dans la documentation
grep -r "mot-clé" *.md

# Voir la structure
tree -L 2
```

## ❓ FAQ rapide

**Q: Par où commencer ?**  
A: [START_HERE.md](START_HERE.md)

**Q: Comment installer ?**  
A: [INSTALLATION.md](INSTALLATION.md)

**Q: Comment tester ?**  
A: `python test_rag.py`

**Q: Comment débugger ?**  
A: `python debug_chunks.py`

**Q: Comment comparer ?**  
A: `python compare_results.py`

**Q: Où documenter ?**  
A: [RESULTATS_EXPERIMENTATION.md](RESULTATS_EXPERIMENTATION.md)

**Q: Comment améliorer ?**  
A: [AMELIORATIONS_AVANCEES.md](AMELIORATIONS_AVANCEES.md)

---

**Navigation rapide : [Haut de page](#-index---td8-rag-sur-les-films) | [Démarrage](#-démarrage-rapide) | [Documentation](#-documentation-complète) | [Scripts](#-scripts-disponibles)**
