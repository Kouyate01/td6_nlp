# 📊 Résultats d'Expérimentation - RAG Films

## 🎯 Objectif
Documenter les résultats des différentes configurations testées pour optimiser le MRR (Mean Reciprocal Rank).

## 📝 Template pour documenter vos résultats

### Configuration testée : [Nom de votre test]

**Date** : JJ/MM/AAAA  
**Testé par** : [Votre nom]

**Paramètres** :
- `chunk_size` : XXX
- `chunk_overlap` : XXX
- `top_k` : XXX
- `embedding_model` : XXX

**Résultats** :
- **MRR** : X.XXX
- **Nombre de chunks** : XXX
- **Temps d'exécution** : XX secondes

**Observations** :
- [Vos observations sur cette configuration]
- [Points positifs]
- [Points négatifs]

---

## 📈 Résultats des expérimentations

### Baseline (Configuration de départ)

**Date** : [À compléter]  
**Testé par** : [À compléter]

**Paramètres** :
- `chunk_size` : 512
- `chunk_overlap` : 0
- `top_k` : 5
- `embedding_model` : BAAI/bge-base-en-v1.5

**Résultats** :
- **MRR** : [À compléter après premier test]
- **Nombre de chunks** : [À compléter]
- **Temps d'exécution** : [À compléter]

**Observations** :
- Configuration de base pour comparaison

---

### Expérimentation 1 : Réduction de la taille des chunks

**Date** : [À compléter]  
**Testé par** : [À compléter]

**Paramètres** :
- `chunk_size` : 256
- `chunk_overlap` : 0
- `top_k` : 5
- `embedding_model` : BAAI/bge-base-en-v1.5

**Résultats** :
- **MRR** : [À compléter]
- **Nombre de chunks** : [À compléter]
- **Temps d'exécution** : [À compléter]

**Observations** :
- [À compléter]

---

### Expérimentation 2 : Ajout d'overlap

**Date** : [À compléter]  
**Testé par** : [À compléter]

**Paramètres** :
- `chunk_size` : 512
- `chunk_overlap` : 100
- `top_k` : 5
- `embedding_model` : BAAI/bge-base-en-v1.5

**Résultats** :
- **MRR** : [À compléter]
- **Nombre de chunks** : [À compléter]
- **Temps d'exécution** : [À compléter]

**Observations** :
- [À compléter]

---

### Expérimentation 3 : Augmentation du top_k

**Date** : [À compléter]  
**Testé par** : [À compléter]

**Paramètres** :
- `chunk_size` : 512
- `chunk_overlap` : 0
- `top_k` : 7
- `embedding_model` : BAAI/bge-base-en-v1.5

**Résultats** :
- **MRR** : [À compléter]
- **Nombre de chunks** : [À compléter]
- **Temps d'exécution** : [À compléter]

**Observations** :
- [À compléter]

---

## 🏆 Meilleure configuration trouvée

**Paramètres** :
- `chunk_size` : [À compléter]
- `chunk_overlap` : [À compléter]
- `top_k` : [À compléter]
- `embedding_model` : [À compléter]

**Résultats** :
- **MRR** : [À compléter]
- **Amélioration vs baseline** : +X.XX%

**Pourquoi cette configuration fonctionne bien** :
- [À compléter]

---

## 💡 Insights et apprentissages

### Ce qui fonctionne bien :
- [À compléter au fur et à mesure]

### Ce qui ne fonctionne pas :
- [À compléter au fur et à mesure]

### Hypothèses à tester :
- [À compléter au fur et à mesure]

---

## 📊 Tableau récapitulatif

| Config | chunk_size | overlap | top_k | MRR | Nb chunks | Amélioration |
|--------|-----------|---------|-------|-----|-----------|--------------|
| Baseline | 512 | 0 | 5 | ? | ? | - |
| Exp 1 | 256 | 0 | 5 | ? | ? | ? |
| Exp 2 | 512 | 100 | 5 | ? | ? | ? |
| Exp 3 | 512 | 0 | 7 | ? | ? | ? |

---

## 🎓 Conclusions

[À remplir à la fin du TD avec les conclusions du groupe]

### Principaux enseignements :
1. [À compléter]
2. [À compléter]
3. [À compléter]

### Recommandations pour de futurs projets RAG :
1. [À compléter]
2. [À compléter]
3. [À compléter]
