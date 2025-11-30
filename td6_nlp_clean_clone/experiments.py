"""
Script pour tester différentes configurations du RAG
"""
from src_rag import evaluate
import itertools

# Définir les paramètres à tester
chunk_sizes = [256, 384, 512, 768]
chunk_overlaps = [0, 50, 100]
top_ks = [3, 5, 7]

# Générer toutes les combinaisons (attention : peut être long !)
# Pour commencer, on teste quelques configurations intéressantes
configs_to_test = [
    # Configuration de base
    {"chunk_size": 512, "chunk_overlap": 0, "top_k": 5},
    
    # Tester différentes tailles de chunks
    {"chunk_size": 256, "chunk_overlap": 0, "top_k": 5},
    {"chunk_size": 384, "chunk_overlap": 0, "top_k": 5},
    {"chunk_size": 768, "chunk_overlap": 0, "top_k": 5},
    
    # Tester l'overlap
    {"chunk_size": 512, "chunk_overlap": 50, "top_k": 5},
    {"chunk_size": 512, "chunk_overlap": 100, "top_k": 5},
    
    # Tester le nombre de chunks récupérés
    {"chunk_size": 512, "chunk_overlap": 0, "top_k": 3},
    {"chunk_size": 512, "chunk_overlap": 0, "top_k": 7},
    
    # Combinaisons prometteuses
    {"chunk_size": 384, "chunk_overlap": 50, "top_k": 5},
    {"chunk_size": 512, "chunk_overlap": 100, "top_k": 7},
]

print("=" * 80)
print("EXPÉRIMENTATION RAG - Test de différentes configurations")
print("=" * 80)
print(f"\nNombre de configurations à tester : {len(configs_to_test)}\n")

results = []

for i, model_config in enumerate(configs_to_test, 1):
    print(f"\n[{i}/{len(configs_to_test)}] Test de la configuration :")
    print(f"  - chunk_size: {model_config['chunk_size']}")
    print(f"  - chunk_overlap: {model_config['chunk_overlap']}")
    print(f"  - top_k: {model_config['top_k']}")
    print("-" * 80)
    
    config = {"model": model_config}
    
    try:
        rag = evaluate.run_evaluate_retrieval(config)
        print(f"✓ Configuration testée avec succès")
    except Exception as e:
        print(f"✗ Erreur lors du test : {e}")
    
    print("-" * 80)

print("\n" + "=" * 80)
print("EXPÉRIMENTATION TERMINÉE !")
print("=" * 80)
print("\nConsultez MLflow pour comparer les résultats :")
print("  mlflow ui")
print("\nOuvrez ensuite http://localhost:5000 dans votre navigateur")
