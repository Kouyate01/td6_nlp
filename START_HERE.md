# 🎬 TD8 - RAG sur les Films - COMMENCEZ ICI !

## 🚀 Démarrage en 5 minutes

### 1️⃣ Installer les dépendances
```bash
uv sync
```

### 2️⃣ Configurer l'API Groq
1. Allez sur https://console.groq.com/
2. Créez un compte et générez une clé API
3. Ouvrez `config.yml` et remplacez `YOUR-GROQ-KEY` par votre clé

### 3️⃣ Tester l'installation
```bash
python quick_test.py
```

### 4️⃣ Lancer votre première évaluation
```bash
python test_rag.py
```

### 5️⃣ Voir les résultats
```bash
mlflow ui
```
Puis ouvrez http://localhost:5000 dans votre navigateur

---

## 📖 Documentation disponible

| Fichier | Description | Quand l'utiliser |
|---------|-------------|------------------|
| **README_TD8.md** | Guide complet du TD | Pour comprendre le projet |
| **GUIDE_TD.md** | Guide étape par étape | Pour suivre le TD |
| **COMMANDES_UTILES.md** | Référence des commandes | Quand vous cherchez une commande |
| **AMELIORATIONS_AVANCEES.md** | Idées d'amélioration | Pour aller plus loin |
| **RESULTATS_EXPERIMENTATION.md** | Template de résultats | Pour documenter vos tests |
| **RECAP_TD8.md** | Récapitulatif complet | Vue d'ensemble du projet |

---

## 🎯 Votre mission

**Optimiser le MRR (Mean Reciprocal Rank) du système RAG**

### Paramètres à tester :
- ✅ `chunk_size` : 256, 384, 512, 768, 1024
- ✅ `chunk_overlap` : 0, 50, 100, 128
- ✅ `top_k` : 3, 5, 7, 10
- ✅ `embedding_model` : différents modèles

### Comment ?
1. Modifiez les paramètres dans `test_rag.py`
2. Lancez l'évaluation
3. Consultez les résultats dans MLflow
4. Documentez dans `RESULTATS_EXPERIMENTATION.md`
5. Répétez !

---

## 🛠️ Scripts disponibles

| Script | Usage | Description |
|--------|-------|-------------|
| `quick_test.py` | Test rapide | Vérifie que tout fonctionne |
| `test_rag.py` | Évaluation simple | Teste une configuration |
| `experiments.py` | Tests multiples | Teste plusieurs configs d'un coup |
| `compare_results.py` | Comparaison | Compare tous vos résultats |
| `debug_chunks.py` | Debug | Visualise les chunks créés |

---

## 💡 Exemple de workflow

```bash
# 1. Tester la config de base
python test_rag.py

# 2. Modifier les paramètres dans test_rag.py
# Par exemple : chunk_size=384, chunk_overlap=50

# 3. Relancer
python test_rag.py

# 4. Comparer les résultats
python compare_results.py

# 5. Répéter jusqu'à obtenir le meilleur MRR !
```

---

## 🏆 Objectif

**Obtenir le meilleur MRR possible !**

- Configuration de base : MRR ≈ ? (à découvrir)
- Objectif : MRR > 0.8
- Challenge : MRR > 0.9

---

## 👥 Travail en groupe

1. **Formez un groupe** de 4-8 personnes
2. **Répartissez-vous** les paramètres à tester
3. **Partagez** vos résultats via MLflow
4. **Intégrez** les meilleures configurations
5. **Gagnez** ensemble ! 🎉

---

## ❓ Besoin d'aide ?

- 📖 Consultez `README_TD8.md` pour le guide complet
- 🔧 Utilisez `COMMANDES_UTILES.md` pour les commandes
- 🐛 Lancez `debug_chunks.py` pour comprendre ce qui se passe
- 💬 Demandez à votre groupe ou à l'enseignant

---

## ✅ Checklist rapide

- [ ] Dépendances installées (`uv sync`)
- [ ] Clé API Groq configurée dans `config.yml`
- [ ] Test rapide réussi (`python quick_test.py`)
- [ ] Première évaluation lancée (`python test_rag.py`)
- [ ] MLflow accessible (http://localhost:5000)
- [ ] Prêt à optimiser ! 🚀

---

**C'est parti ! Bon courage ! 🎬**
