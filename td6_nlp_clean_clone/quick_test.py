"""
Test rapide pour vérifier que le RAG fonctionne
"""
import yaml
from pathlib import Path
from src_rag.models import RAG

# Vérifier la configuration
print("=" * 60)
print("Test rapide du RAG")
print("=" * 60)

# 1. Vérifier le fichier de config
print("\n1. Vérification de la configuration...")
try:
    config = yaml.safe_load(open("config.yml"))
    if config["groq_key"] == "YOUR-GROQ-KEY":
        print("⚠️  ATTENTION : Vous devez configurer votre clé API Groq dans config.yml")
        print("   Visitez https://console.groq.com/ pour obtenir une clé")
    else:
        print("✓ Clé API Groq configurée")
except Exception as e:
    print(f"✗ Erreur lors de la lecture de config.yml : {e}")

# 2. Vérifier les fichiers de données
print("\n2. Vérification des fichiers de données...")
wiki_folder = Path("td8/wiki")
questions_file = Path("td8/questions.csv")

if wiki_folder.exists():
    files = list(wiki_folder.glob("*.md"))
    print(f"✓ Dossier wiki trouvé avec {len(files)} fichiers")
    for f in files:
        print(f"  - {f.name}")
else:
    print("✗ Dossier td8/wiki non trouvé")

if questions_file.exists():
    print(f"✓ Fichier questions.csv trouvé")
else:
    print("✗ Fichier td8/questions.csv non trouvé")

# 3. Tester le chargement du RAG
print("\n3. Test du chargement du RAG...")
try:
    rag = RAG(chunk_size=512, chunk_overlap=0, top_k=5)
    print("✓ RAG initialisé avec succès")
    
    # Charger un fichier de test
    test_file = Path("td8/wiki/Inception.md")
    if test_file.exists():
        print(f"\n4. Test de chargement d'un fichier ({test_file.name})...")
        rag.load_files([test_file])
        chunks = rag.get_chunks()
        print(f"✓ Fichier chargé : {len(chunks)} chunks créés")
        
        # Tester une recherche
        print("\n5. Test de recherche...")
        test_query = "Who directed Inception?"
        context = rag._get_context(test_query)
        print(f"✓ Recherche effectuée : {len(context)} chunks récupérés")
        print(f"\nPremier chunk récupéré :")
        print("-" * 60)
        print(context[0][:200] + "...")
        print("-" * 60)
        
except Exception as e:
    print(f"✗ Erreur : {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("Test terminé !")
print("=" * 60)
print("\nProchaines étapes :")
print("1. Configurez votre clé API Groq dans config.yml")
print("2. Lancez : python test_rag.py")
print("3. Consultez les résultats avec : mlflow ui")
