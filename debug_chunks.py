"""
Script pour visualiser et débugger les chunks créés
"""
from pathlib import Path
from src_rag.models import RAG
import pandas as pd

def visualize_chunks(filename, chunk_size=512, chunk_overlap=0):
    """Visualise les chunks créés pour un fichier"""
    print("=" * 80)
    print(f"VISUALISATION DES CHUNKS - {filename.name}")
    print("=" * 80)
    print(f"Paramètres : chunk_size={chunk_size}, chunk_overlap={chunk_overlap}")
    print("=" * 80)
    
    # Créer le RAG
    rag = RAG(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    rag.load_files([filename])
    
    chunks = rag.get_chunks()
    
    print(f"\nNombre total de chunks : {len(chunks)}")
    print(f"Taille moyenne : {sum(len(c) for c in chunks) / len(chunks):.0f} caractères")
    
    # Afficher quelques chunks
    print("\n" + "=" * 80)
    print("PREMIERS CHUNKS")
    print("=" * 80)
    
    for i, chunk in enumerate(chunks[:5], 1):
        print(f"\n--- Chunk {i} ({len(chunk)} caractères) ---")
        print(chunk[:300])
        if len(chunk) > 300:
            print("...")
        print("-" * 80)
    
    return chunks

def test_search(filename, query, chunk_size=512, chunk_overlap=0, top_k=5):
    """Teste une recherche et affiche les résultats"""
    print("\n" + "=" * 80)
    print(f"TEST DE RECHERCHE")
    print("=" * 80)
    print(f"Question : {query}")
    print(f"Paramètres : chunk_size={chunk_size}, chunk_overlap={chunk_overlap}, top_k={top_k}")
    print("=" * 80)
    
    # Créer le RAG
    rag = RAG(chunk_size=chunk_size, chunk_overlap=chunk_overlap, top_k=top_k)
    rag.load_files([filename])
    
    # Rechercher
    context = rag._get_context(query)
    
    print(f"\nChunks récupérés : {len(context)}")
    
    for i, chunk in enumerate(context, 1):
        print(f"\n--- Chunk {i} (score de pertinence : rang {i}) ---")
        print(chunk[:400])
        if len(chunk) > 400:
            print("...")
        print("-" * 80)
    
    return context

def analyze_questions(questions_file, wiki_folder):
    """Analyse les questions et trouve les chunks correspondants"""
    print("\n" + "=" * 80)
    print("ANALYSE DES QUESTIONS")
    print("=" * 80)
    
    # Charger les questions
    df = pd.read_csv(questions_file, sep=";")
    
    # Charger tous les films
    files = list(wiki_folder.glob("*.md"))
    rag = RAG(chunk_size=512, chunk_overlap=0, top_k=5)
    rag.load_files(files)
    
    print(f"\nNombre de questions : {len(df)}")
    print(f"Nombre de chunks total : {len(rag.get_chunks())}")
    
    # Analyser quelques questions
    print("\n" + "=" * 80)
    print("ANALYSE DE QUELQUES QUESTIONS")
    print("=" * 80)
    
    for idx in range(min(3, len(df))):
        row = df.iloc[idx]
        print(f"\n--- Question {idx + 1} ---")
        print(f"Q: {row['question']}")
        print(f"Réponse attendue: {row['expected_reply']}")
        print(f"Texte à trouver: {row['text_answering'][:100]}...")
        
        # Chercher
        context = rag._get_context(row['question'])
        
        # Vérifier si le texte est dans les chunks récupérés
        found = False
        for i, chunk in enumerate(context, 1):
            if row['text_answering'] in chunk:
                print(f"✓ Texte trouvé dans le chunk {i}")
                found = True
                break
        
        if not found:
            print("✗ Texte NON trouvé dans les chunks récupérés")
            # Chercher dans tous les chunks
            all_chunks = rag.get_chunks()
            for i, chunk in enumerate(all_chunks, 1):
                if row['text_answering'] in chunk:
                    print(f"  → Mais présent dans le chunk {i} (non récupéré)")
                    break
        
        print("-" * 80)

def compare_configurations():
    """Compare différentes configurations de chunking"""
    print("\n" + "=" * 80)
    print("COMPARAISON DE CONFIGURATIONS")
    print("=" * 80)
    
    filename = Path("td8/wiki/Inception.md")
    configs = [
        {"chunk_size": 256, "chunk_overlap": 0},
        {"chunk_size": 512, "chunk_overlap": 0},
        {"chunk_size": 512, "chunk_overlap": 100},
        {"chunk_size": 768, "chunk_overlap": 0},
    ]
    
    results = []
    
    for config in configs:
        rag = RAG(**config)
        rag.load_files([filename])
        chunks = rag.get_chunks()
        
        avg_length = sum(len(c) for c in chunks) / len(chunks)
        
        results.append({
            "chunk_size": config["chunk_size"],
            "chunk_overlap": config["chunk_overlap"],
            "nb_chunks": len(chunks),
            "avg_length": avg_length
        })
    
    df_results = pd.DataFrame(results)
    print("\n")
    print(df_results.to_string(index=False))
    print("\n" + "=" * 80)

if __name__ == "__main__":
    import sys
    
    # Fichiers par défaut
    wiki_folder = Path("td8/wiki")
    questions_file = Path("td8/questions.csv")
    
    print("\n🔍 OUTIL DE DEBUG DES CHUNKS\n")
    print("Options :")
    print("1. Visualiser les chunks d'un fichier")
    print("2. Tester une recherche")
    print("3. Analyser les questions")
    print("4. Comparer les configurations")
    print("5. Tout exécuter")
    
    choice = input("\nVotre choix (1-5) : ")
    
    if choice == "1":
        print("\nFichiers disponibles :")
        files = list(wiki_folder.glob("*.md"))
        for i, f in enumerate(files, 1):
            print(f"{i}. {f.name}")
        
        file_choice = int(input("\nChoisir un fichier (1-5) : ")) - 1
        chunk_size = int(input("Chunk size (défaut 512) : ") or "512")
        chunk_overlap = int(input("Chunk overlap (défaut 0) : ") or "0")
        
        visualize_chunks(files[file_choice], chunk_size, chunk_overlap)
        
    elif choice == "2":
        print("\nFichiers disponibles :")
        files = list(wiki_folder.glob("*.md"))
        for i, f in enumerate(files, 1):
            print(f"{i}. {f.name}")
        
        file_choice = int(input("\nChoisir un fichier (1-5) : ")) - 1
        query = input("Question : ")
        chunk_size = int(input("Chunk size (défaut 512) : ") or "512")
        chunk_overlap = int(input("Chunk overlap (défaut 0) : ") or "0")
        top_k = int(input("Top K (défaut 5) : ") or "5")
        
        test_search(files[file_choice], query, chunk_size, chunk_overlap, top_k)
        
    elif choice == "3":
        analyze_questions(questions_file, wiki_folder)
        
    elif choice == "4":
        compare_configurations()
        
    elif choice == "5":
        # Tout exécuter
        print("\n1. Visualisation des chunks")
        visualize_chunks(wiki_folder / "Inception.md")
        
        print("\n2. Test de recherche")
        test_search(
            wiki_folder / "Inception.md",
            "Who directed Inception?"
        )
        
        print("\n3. Analyse des questions")
        analyze_questions(questions_file, wiki_folder)
        
        print("\n4. Comparaison des configurations")
        compare_configurations()
    
    else:
        print("Choix invalide")
