"""
Script pour tester et évaluer le RAG sur les films
"""
from src_rag import evaluate

# Configuration de base
config = {
    "model": {
        "chunk_size": 512,
        # Paramètres à optimiser :
        # - chunk_size: taille des chunks (256, 512, 1024, etc.)
        # - overlap: chevauchement entre chunks (à ajouter dans models.py)
        # - small2big: récupération de contexte élargi (à implémenter)
    }
}

print("=" * 60)
print("Évaluation du RAG - Retrieval (MRR)")
print("=" * 60)

# Évaluation de la récupération (retrieval)
rag = evaluate.run_evaluate_retrieval(config)

print("\n" + "=" * 60)
print("Évaluation terminée ! Consultez MLflow pour les résultats.")
print("Pour lancer MLflow UI : mlflow ui")
print("=" * 60)
