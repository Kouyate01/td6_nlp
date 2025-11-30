"""
Script de vérification complète de l'installation et de la configuration
"""
import sys
from pathlib import Path

def check_mark(condition):
    return "✓" if condition else "✗"

def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def check_python_version():
    """Vérifie la version de Python"""
    version = sys.version_info
    is_ok = version.major == 3 and version.minor >= 11
    status = check_mark(is_ok)
    print(f"{status} Python {version.major}.{version.minor}.{version.micro}", end="")
    if is_ok:
        print(" (OK)")
    else:
        print(" (Requis: Python 3.11+)")
    return is_ok

def check_imports():
    """Vérifie que tous les modules nécessaires sont installés"""
    modules = {
        "yaml": "PyYAML",
        "mlflow": "MLflow",
        "pandas": "Pandas",
        "numpy": "NumPy",
        "openai": "OpenAI",
        "tiktoken": "TikToken",
        "sentence_transformers": "Sentence-Transformers",
        "sklearn": "Scikit-learn",
        "tqdm": "TQDM",
        "FlagEmbedding": "FlagEmbedding",
    }
    
    all_ok = True
    for module, name in modules.items():
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} (manquant)")
            all_ok = False
    
    return all_ok

def check_config():
    """Vérifie la configuration"""
    config_file = Path("config.yml")
    
    if not config_file.exists():
        print("✗ config.yml n'existe pas")
        return False
    
    print("✓ config.yml existe")
    
    try:
        import yaml
        config = yaml.safe_load(open(config_file))
        
        if "groq_key" not in config:
            print("✗ groq_key manquant dans config.yml")
            return False
        
        if config["groq_key"] == "YOUR-GROQ-KEY":
            print("⚠️  groq_key non configuré (utilisez votre clé API Groq)")
            return False
        
        print("✓ groq_key configuré")
        return True
        
    except Exception as e:
        print(f"✗ Erreur lors de la lecture de config.yml: {e}")
        return False

def check_data_files():
    """Vérifie la présence des fichiers de données"""
    wiki_folder = Path("td8/wiki")
    questions_file = Path("td8/questions.csv")
    
    all_ok = True
    
    if not wiki_folder.exists():
        print("✗ Dossier td8/wiki manquant")
        all_ok = False
    else:
        files = list(wiki_folder.glob("*.md"))
        if len(files) == 5:
            print(f"✓ Dossier td8/wiki avec {len(files)} fichiers")
            for f in files:
                print(f"  - {f.name}")
        else:
            print(f"⚠️  Dossier td8/wiki avec {len(files)} fichiers (attendu: 5)")
            all_ok = False
    
    if not questions_file.exists():
        print("✗ Fichier td8/questions.csv manquant")
        all_ok = False
    else:
        import pandas as pd
        df = pd.read_csv(questions_file, sep=";")
        print(f"✓ Fichier td8/questions.csv avec {len(df)} questions")
    
    return all_ok

def check_src_files():
    """Vérifie la présence des fichiers source"""
    files = [
        "src_rag/models.py",
        "src_rag/evaluate.py",
    ]
    
    all_ok = True
    for file in files:
        if Path(file).exists():
            print(f"✓ {file}")
        else:
            print(f"✗ {file} manquant")
            all_ok = False
    
    return all_ok

def check_scripts():
    """Vérifie la présence des scripts"""
    scripts = [
        "quick_test.py",
        "test_rag.py",
        "experiments.py",
        "compare_results.py",
        "debug_chunks.py",
    ]
    
    all_ok = True
    for script in scripts:
        if Path(script).exists():
            print(f"✓ {script}")
        else:
            print(f"✗ {script} manquant")
            all_ok = False
    
    return all_ok

def check_documentation():
    """Vérifie la présence de la documentation"""
    docs = [
        "START_HERE.md",
        "README_TD8.md",
        "GUIDE_TD.md",
        "COMMANDES_UTILES.md",
        "AMELIORATIONS_AVANCEES.md",
        "RESULTATS_EXPERIMENTATION.md",
        "RECAP_TD8.md",
        "INSTALLATION.md",
    ]
    
    count = sum(1 for doc in docs if Path(doc).exists())
    print(f"✓ {count}/{len(docs)} fichiers de documentation présents")
    
    return count == len(docs)

def test_rag_import():
    """Teste l'import du RAG"""
    try:
        from src_rag import models, evaluate
        print("✓ Import de src_rag.models")
        print("✓ Import de src_rag.evaluate")
        
        # Tester la création d'une instance
        rag = models.RAG(chunk_size=512)
        print("✓ Création d'une instance RAG")
        
        return True
    except Exception as e:
        print(f"✗ Erreur lors de l'import: {e}")
        return False

def test_groq_api():
    """Teste la connexion à l'API Groq"""
    try:
        import yaml
        import openai
        
        config = yaml.safe_load(open("config.yml"))
        
        if config["groq_key"] == "YOUR-GROQ-KEY":
            print("⚠️  Clé API Groq non configurée (test ignoré)")
            return None
        
        client = openai.OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=config["groq_key"],
        )
        
        # Test simple
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": "Say 'OK' if you can read this."}],
            model="openai/gpt-oss-20b",
            max_tokens=10,
        )
        
        print("✓ Connexion à l'API Groq réussie")
        return True
        
    except Exception as e:
        print(f"✗ Erreur de connexion à l'API Groq: {e}")
        return False

def main():
    print("\n" + "=" * 70)
    print("  VÉRIFICATION DE L'INSTALLATION - TD8 RAG")
    print("=" * 70)
    
    results = {}
    
    # 1. Version Python
    print_section("1. Version Python")
    results["python"] = check_python_version()
    
    # 2. Modules Python
    print_section("2. Modules Python")
    results["modules"] = check_imports()
    
    # 3. Configuration
    print_section("3. Configuration")
    results["config"] = check_config()
    
    # 4. Fichiers de données
    print_section("4. Fichiers de données")
    results["data"] = check_data_files()
    
    # 5. Fichiers source
    print_section("5. Fichiers source")
    results["src"] = check_src_files()
    
    # 6. Scripts
    print_section("6. Scripts")
    results["scripts"] = check_scripts()
    
    # 7. Documentation
    print_section("7. Documentation")
    results["docs"] = check_documentation()
    
    # 8. Test d'import
    print_section("8. Test d'import du RAG")
    results["import"] = test_rag_import()
    
    # 9. Test API Groq
    print_section("9. Test de l'API Groq")
    results["api"] = test_groq_api()
    
    # Résumé
    print("\n" + "=" * 70)
    print("  RÉSUMÉ")
    print("=" * 70)
    
    total = len([v for v in results.values() if v is not None])
    passed = len([v for v in results.values() if v is True])
    
    print(f"\nTests réussis : {passed}/{total}")
    
    if all(v in [True, None] for v in results.values()):
        print("\n🎉 Tout est prêt ! Vous pouvez commencer le TD.")
        print("\nProchaines étapes :")
        print("1. Consultez START_HERE.md pour démarrer")
        print("2. Lancez : python test_rag.py")
        print("3. Consultez les résultats : mlflow ui")
    else:
        print("\n⚠️  Certains éléments nécessitent votre attention :")
        
        if not results["python"]:
            print("  - Installez Python 3.11 ou supérieur")
        
        if not results["modules"]:
            print("  - Installez les dépendances : uv sync")
        
        if not results["config"]:
            print("  - Configurez votre clé API Groq dans config.yml")
        
        if not results["data"]:
            print("  - Vérifiez la présence des fichiers dans td8/")
        
        if not results["src"]:
            print("  - Vérifiez la présence des fichiers source")
        
        if not results["import"]:
            print("  - Réinstallez les dépendances : uv sync --reinstall")
        
        if results["api"] is False:
            print("  - Vérifiez votre clé API Groq")
        
        print("\nConsultez INSTALLATION.md pour plus d'aide.")
    
    print("\n" + "=" * 70 + "\n")

if __name__ == "__main__":
    main()
