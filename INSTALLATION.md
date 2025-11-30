# 📦 Guide d'Installation - TD8

## Prérequis

- Python 3.11 ou supérieur
- Git (pour le travail en groupe)
- Un compte Groq (gratuit)

## Installation de uv (gestionnaire de paquets Python)

### Windows

#### Option 1 : PowerShell (recommandé)
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Option 2 : pip
```bash
pip install uv
```

### Linux / macOS

#### Option 1 : Script d'installation
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Option 2 : pip
```bash
pip install uv
```

### Vérifier l'installation
```bash
uv --version
```

## Installation du projet

### 1. Cloner le dépôt (si nécessaire)
```bash
git clone <url-du-repo>
cd nlp_esgi
```

### 2. Installer les dépendances
```bash
uv sync
```

Cette commande va :
- Créer un environnement virtuel
- Installer toutes les dépendances nécessaires
- Configurer le projet

### 3. Vérifier l'installation
```bash
python quick_test.py
```

## Configuration de l'API Groq

### 1. Créer un compte
1. Allez sur https://console.groq.com/
2. Créez un compte (gratuit)
3. Vérifiez votre email

### 2. Générer une clé API
1. Connectez-vous à https://console.groq.com/
2. Allez dans "API Keys"
3. Cliquez sur "Create API Key"
4. Donnez un nom à votre clé (ex: "TD8-RAG")
5. Copiez la clé (elle commence par `gsk_`)

### 3. Configurer le projet
1. Ouvrez le fichier `config.yml`
2. Remplacez `YOUR-GROQ-KEY` par votre clé :

```yaml
groq_key: gsk_votre_cle_ici

mlflow_experiment: "/RAG_Movies"
```

⚠️ **Important** : Ne partagez jamais votre clé API publiquement !

## Dépendances principales

Le projet utilise les bibliothèques suivantes :

- **MLflow** : Suivi des expérimentations
- **FlagEmbedding** : Modèles d'embedding
- **OpenAI** : Client pour l'API Groq
- **Sentence-Transformers** : Embeddings sémantiques
- **Pandas** : Manipulation de données
- **Scikit-learn** : Métriques et similarité
- **TikToken** : Tokenization
- **PyYAML** : Configuration
- **TQDM** : Barres de progression

Toutes ces dépendances sont installées automatiquement avec `uv sync`.

## Problèmes courants

### "uv: command not found"

**Solution** : uv n'est pas dans votre PATH

Windows :
```powershell
# Redémarrez votre terminal après l'installation
# Ou ajoutez manuellement au PATH
```

Linux/macOS :
```bash
# Ajoutez à votre .bashrc ou .zshrc
export PATH="$HOME/.cargo/bin:$PATH"
source ~/.bashrc  # ou ~/.zshrc
```

### "Python version not found"

**Solution** : Installez Python 3.11+

Windows :
- Téléchargez depuis https://www.python.org/downloads/
- Ou utilisez `winget install Python.Python.3.11`

Linux :
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv
```

macOS :
```bash
brew install python@3.11
```

### "Permission denied" lors de l'installation

**Solution** : Utilisez les droits administrateur

Windows :
```powershell
# Lancez PowerShell en tant qu'administrateur
```

Linux/macOS :
```bash
# N'utilisez PAS sudo avec uv
# Si nécessaire, corrigez les permissions :
chmod +x ~/.cargo/bin/uv
```

### "SSL Certificate Error"

**Solution** : Problème de certificat

```bash
# Windows
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org uv

# Linux/macOS
pip install --upgrade certifi
```

### "No module named 'FlagEmbedding'"

**Solution** : Les dépendances ne sont pas installées

```bash
# Réinstallez les dépendances
uv sync --reinstall
```

### "CUDA not available" ou erreurs GPU

**Solution** : C'est normal si vous n'avez pas de GPU NVIDIA

Le projet fonctionne aussi sur CPU, c'est juste un peu plus lent.
Les modèles sont configurés pour utiliser le CPU par défaut.

## Vérification complète

Après l'installation, vérifiez que tout fonctionne :

```bash
# 1. Vérifier uv
uv --version

# 2. Vérifier Python
python --version

# 3. Vérifier les imports
python -c "from src_rag import models, evaluate; print('✓ Imports OK')"

# 4. Vérifier la configuration
python -c "import yaml; conf = yaml.safe_load(open('config.yml')); print('✓ Config OK' if conf['groq_key'] != 'YOUR-GROQ-KEY' else '✗ Configurez votre clé API')"

# 5. Test complet
python quick_test.py
```

## Installation alternative (sans uv)

Si vous ne pouvez pas installer uv, vous pouvez utiliser pip :

```bash
# Créer un environnement virtuel
python -m venv .venv

# Activer l'environnement
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

# Installer les dépendances
pip install mlflow flagembedding openai pandas scikit-learn sentence-transformers tiktoken pyyaml tqdm torch transformers jupyter click evaluate nltk seqeval

# Vérifier
python quick_test.py
```

## Ressources

- [Documentation uv](https://github.com/astral-sh/uv)
- [Documentation Python](https://docs.python.org/3/)
- [Documentation Groq](https://console.groq.com/docs)
- [Documentation MLflow](https://mlflow.org/docs/latest/index.html)

## Support

Si vous rencontrez des problèmes :

1. Consultez cette documentation
2. Vérifiez les messages d'erreur
3. Cherchez sur Google/Stack Overflow
4. Demandez à votre groupe
5. Contactez l'enseignant

---

**Une fois l'installation terminée, consultez `START_HERE.md` pour commencer le TD ! 🚀**
