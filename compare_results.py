"""
Script pour comparer les résultats de différentes expérimentations MLflow
"""
import mlflow
import pandas as pd
from pathlib import Path

def get_all_experiments():
    """Récupère tous les runs de l'expérience RAG_Movies_clean"""
    mlflow.set_experiment("RAG_Movies_clean")
    
    # Récupérer tous les runs
    runs = mlflow.search_runs(
        experiment_names=["RAG_Movies_clean"],
        order_by=["metrics.mrr DESC"]
    )
    
    return runs

def display_results(runs):
    """Affiche les résultats de manière lisible"""
    if len(runs) == 0:
        print("Aucune expérimentation trouvée.")
        print("Lancez d'abord : python test_rag.py")
        return
    
    print("=" * 100)
    print("COMPARAISON DES RÉSULTATS")
    print("=" * 100)
    
    # Sélectionner les colonnes intéressantes
    columns_to_show = [
        'metrics.mrr',
        'metrics.nb_chunks',
        'params.model',
        'start_time',
        'tags.mlflow.runName'
    ]
    
    # Filtrer les colonnes qui existent
    available_columns = [col for col in columns_to_show if col in runs.columns]
    
    df_display = runs[available_columns].copy()
    
    # Renommer pour plus de clarté
    rename_map = {
        'metrics.mrr': 'MRR',
        'metrics.nb_chunks': 'Nb Chunks',
        'params.model': 'Configuration',
        'start_time': 'Date',
        'tags.mlflow.runName': 'Nom'
    }
    
    df_display = df_display.rename(columns={k: v for k, v in rename_map.items() if k in df_display.columns})
    
    # Afficher le tableau
    print("\nTop 10 des meilleures configurations (par MRR) :\n")
    print(df_display.head(10).to_string(index=False))
    
    # Statistiques
    if 'MRR' in df_display.columns:
        print("\n" + "=" * 100)
        print("STATISTIQUES")
        print("=" * 100)
        print(f"Nombre total d'expérimentations : {len(runs)}")
        print(f"Meilleur MRR : {df_display['MRR'].max():.4f}")
        print(f"MRR moyen : {df_display['MRR'].mean():.4f}")
        print(f"MRR médian : {df_display['MRR'].median():.4f}")
        print(f"Pire MRR : {df_display['MRR'].min():.4f}")
        
        # Amélioration
        if len(runs) > 1:
            improvement = ((df_display['MRR'].max() - df_display['MRR'].min()) / df_display['MRR'].min()) * 100
            print(f"\nAmélioration max vs min : +{improvement:.2f}%")
    
    print("\n" + "=" * 100)

def export_results(runs, filename="resultats_experiments.csv"):
    """Exporte les résultats dans un fichier CSV"""
    if len(runs) > 0:
        runs.to_csv(filename, index=False)
        print(f"\n✓ Résultats exportés dans {filename}")

if __name__ == "__main__":
    print("\nRécupération des résultats depuis MLflow...\n")
    
    try:
        runs = get_all_experiments()
        display_results(runs)
        
        # Demander si on veut exporter
        export = input("\nVoulez-vous exporter les résultats en CSV ? (o/n) : ")
        if export.lower() in ['o', 'oui', 'y', 'yes']:
            export_results(runs)
        
    except Exception as e:
        print(f"Erreur : {e}")
        print("\nAssurez-vous que :")
        print("1. Vous avez lancé au moins une expérimentation")
        print("2. MLflow est correctement configuré")
        print("\nPour lancer une expérimentation : python test_rag.py")
