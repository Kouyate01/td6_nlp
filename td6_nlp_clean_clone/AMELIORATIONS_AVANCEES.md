# 🚀 Améliorations Avancées du RAG

Ce document présente des idées d'amélioration avancées pour aller au-delà de l'optimisation des paramètres de base.

## 1. 📏 Small2Big Retrieval

### Concept
Utiliser de petits chunks pour la recherche (plus précis) mais retourner des chunks plus grands pour le contexte (plus d'information).

### Implémentation

```python
# Dans src_rag/models.py

class RAG:
    def __init__(self, chunk_size=256, big_chunk_size=512, ...):
        self._chunk_size = chunk_size  # Pour la recherche
        self._big_chunk_size = big_chunk_size  # Pour le contexte
        self._small_chunks = []
        self._big_chunks = []
        self._chunk_to_big_chunk = {}  # Mapping petit -> grand
        
    def _compute_chunks(self, texts):
        # Créer les petits chunks
        small_chunks = chunk_markdown(texts, self._chunk_size)
        
        # Créer les grands chunks
        big_chunks = chunk_markdown(texts, self._big_chunk_size)
        
        # Créer le mapping (à implémenter)
        # ...
        
    def _get_context(self, query):
        # Chercher avec les petits chunks
        query_embedding = self.embed_questions([query])
        sim_scores = query_embedding @ self._small_corpus_embedding.T
        indexes = list(np.argsort(sim_scores[0]))[-self._top_k:]
        
        # Retourner les grands chunks correspondants
        return [self._big_chunks[self._chunk_to_big_chunk[i]] for i in indexes]
```

### Avantages
- Meilleure précision de recherche
- Plus de contexte pour la génération
- Peut améliorer significativement le MRR

## 2. 🔄 Reranking

### Concept
Après la récupération initiale, réordonner les chunks avec un modèle plus sophistiqué.

### Implémentation

```python
# Installer le modèle de reranking
# uv add sentence-transformers

from sentence_transformers import CrossEncoder

class RAG:
    def __init__(self, ..., use_reranking=False):
        self._use_reranking = use_reranking
        self._reranker = None
        
    def get_reranker(self):
        if not self._reranker:
            self._reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
        return self._reranker
        
    def _get_context(self, query):
        # Récupération initiale (top-20 par exemple)
        query_embedding = self.embed_questions([query])
        sim_scores = query_embedding @ self._corpus_embedding.T
        indexes = list(np.argsort(sim_scores[0]))[-20:]
        candidates = [self._chunks[i] for i in indexes]
        
        if self._use_reranking:
            # Reranking
            reranker = self.get_reranker()
            pairs = [[query, chunk] for chunk in candidates]
            scores = reranker.predict(pairs)
            
            # Trier par score de reranking
            sorted_indexes = np.argsort(scores)[-self._top_k:]
            return [candidates[i] for i in sorted_indexes]
        else:
            return candidates[-self._top_k:]
```

### Avantages
- Améliore la pertinence des chunks sélectionnés
- Peut augmenter le MRR de 10-20%

## 3. 🔍 Hybrid Search (BM25 + Semantic)

### Concept
Combiner la recherche par mots-clés (BM25) avec la recherche sémantique.

### Implémentation

```python
# Installer rank-bm25
# uv add rank-bm25

from rank_bm25 import BM25Okapi
import numpy as np

class RAG:
    def __init__(self, ..., hybrid_alpha=0.5):
        self._hybrid_alpha = hybrid_alpha  # 0 = full BM25, 1 = full semantic
        self._bm25 = None
        
    def _build_bm25_index(self):
        tokenized_chunks = [chunk.lower().split() for chunk in self._chunks]
        self._bm25 = BM25Okapi(tokenized_chunks)
        
    def _get_context(self, query):
        # Score sémantique
        query_embedding = self.embed_questions([query])
        semantic_scores = (query_embedding @ self._corpus_embedding.T)[0]
        
        # Score BM25
        if self._bm25 is None:
            self._build_bm25_index()
        bm25_scores = self._bm25.get_scores(query.lower().split())
        
        # Normaliser les scores
        semantic_scores = (semantic_scores - semantic_scores.min()) / (semantic_scores.max() - semantic_scores.min())
        bm25_scores = (bm25_scores - bm25_scores.min()) / (bm25_scores.max() - bm25_scores.min())
        
        # Combiner
        hybrid_scores = self._hybrid_alpha * semantic_scores + (1 - self._hybrid_alpha) * bm25_scores
        
        # Top-k
        indexes = list(np.argsort(hybrid_scores))[-self._top_k:]
        return [self._chunks[i] for i in indexes]
```

### Avantages
- Capture à la fois la similarité sémantique et lexicale
- Meilleur pour les requêtes avec des noms propres ou termes spécifiques

## 4. 🎯 Query Expansion

### Concept
Reformuler ou étendre la question pour améliorer la recherche.

### Implémentation

```python
class RAG:
    def _expand_query(self, query):
        # Utiliser le LLM pour reformuler
        prompt = f"""Given this question, generate 2 alternative phrasings:
Question: {query}

Alternative 1:
Alternative 2:"""
        
        response = self._client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="openai/gpt-oss-20b",
        )
        
        alternatives = response.choices[0].message.content.split('\n')
        return [query] + alternatives
        
    def _get_context(self, query):
        # Étendre la requête
        queries = self._expand_query(query)
        
        # Chercher avec toutes les variantes
        all_chunks = []
        for q in queries:
            query_embedding = self.embed_questions([q])
            sim_scores = query_embedding @ self._corpus_embedding.T
            indexes = list(np.argsort(sim_scores[0]))[-self._top_k:]
            all_chunks.extend([self._chunks[i] for i in indexes])
        
        # Dédupliquer et garder les top-k
        unique_chunks = list(dict.fromkeys(all_chunks))
        return unique_chunks[:self._top_k]
```

### Avantages
- Capture différentes formulations de la même question
- Améliore le rappel

## 5. 🎬 Filtrage par Film

### Concept
Identifier le film mentionné dans la question et filtrer les chunks.

### Implémentation

```python
class RAG:
    def __init__(self, ...):
        self._chunk_to_movie = {}  # Mapping chunk -> film
        
    def load_files(self, filenames):
        # ... code existant ...
        
        # Associer chaque chunk à son film
        for filename in filenames:
            movie_name = filename.stem  # "Inception", "The Dark Knight", etc.
            # Marquer les chunks de ce film
            # ...
            
    def _extract_movie_from_query(self, query):
        """Extraire le nom du film de la question"""
        movies = ["Inception", "The Dark Knight", "Deadpool", "Fight Club", "Pulp Fiction"]
        for movie in movies:
            if movie.lower() in query.lower():
                return movie
        return None
        
    def _get_context(self, query):
        # Identifier le film
        movie = self._extract_movie_from_query(query)
        
        if movie:
            # Filtrer les chunks de ce film uniquement
            movie_chunks = [i for i, chunk in enumerate(self._chunks) 
                          if self._chunk_to_movie[i] == movie]
            
            # Chercher uniquement dans ces chunks
            query_embedding = self.embed_questions([query])
            movie_embeddings = self._corpus_embedding[movie_chunks]
            sim_scores = query_embedding @ movie_embeddings.T
            indexes = list(np.argsort(sim_scores[0]))[-self._top_k:]
            return [self._chunks[movie_chunks[i]] for i in indexes]
        else:
            # Recherche normale
            return super()._get_context(query)
```

### Avantages
- Réduit le bruit en se concentrant sur le bon film
- Améliore significativement la précision

## 6. 📊 Chunking Intelligent par Sections

### Concept
Découper par sections markdown plutôt que par tokens fixes.

### Implémentation

```python
def chunk_markdown_by_sections(md_text: str, max_tokens: int = 512) -> list[str]:
    """Découpe par sections en respectant la structure markdown"""
    sections = parse_markdown_sections(md_text)
    chunks = []
    current_chunk = ""
    current_tokens = 0
    
    for section in sections:
        # Créer un titre de section
        section_title = " > ".join(section["headers"])
        section_content = f"{section_title}\n{section['content']}"
        section_tokens = count_tokens(section_content)
        
        if current_tokens + section_tokens <= max_tokens:
            # Ajouter à la chunk actuelle
            current_chunk += section_content + "\n"
            current_tokens += section_tokens
        else:
            # Sauvegarder la chunk actuelle et commencer une nouvelle
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = section_content + "\n"
            current_tokens = section_tokens
            
    if current_chunk:
        chunks.append(current_chunk)
        
    return chunks
```

### Avantages
- Préserve la cohérence sémantique
- Les chunks ont plus de sens

## 7. 🧠 Embeddings Multiples

### Concept
Utiliser plusieurs modèles d'embedding et combiner leurs résultats.

### Implémentation

```python
class RAG:
    def __init__(self, ..., embedding_models=['BAAI/bge-base-en-v1.5', 'intfloat/e5-large-v2']):
        self._embedding_models = embedding_models
        self._embedders = []
        self._corpus_embeddings = []
        
    def _get_context(self, query):
        all_scores = []
        
        # Calculer les scores avec chaque modèle
        for embedder, corpus_emb in zip(self._embedders, self._corpus_embeddings):
            query_embedding = embedder.encode([query])
            scores = query_embedding @ corpus_emb.T
            all_scores.append(scores[0])
        
        # Moyenne des scores
        avg_scores = np.mean(all_scores, axis=0)
        
        # Top-k
        indexes = list(np.argsort(avg_scores))[-self._top_k:]
        return [self._chunks[i] for i in indexes]
```

### Avantages
- Plus robuste
- Capture différents aspects sémantiques

## 📊 Tableau Comparatif des Améliorations

| Amélioration | Complexité | Gain MRR estimé | Temps d'implémentation |
|--------------|------------|-----------------|------------------------|
| Small2Big | Moyenne | +5-10% | 2-3h |
| Reranking | Faible | +10-20% | 1-2h |
| Hybrid Search | Moyenne | +5-15% | 2-3h |
| Query Expansion | Élevée | +3-8% | 3-4h |
| Filtrage par Film | Faible | +15-25% | 1h |
| Chunking Intelligent | Moyenne | +5-10% | 2h |
| Embeddings Multiples | Moyenne | +3-7% | 2h |

## 🎯 Stratégie Recommandée

1. **Commencer par** : Filtrage par Film (facile, gros impact)
2. **Ensuite** : Reranking (facile, bon impact)
3. **Puis** : Small2Big ou Hybrid Search
4. **Avancé** : Query Expansion ou Embeddings Multiples

## 💡 Conseils

- Testez une amélioration à la fois
- Mesurez l'impact avec MLflow
- Combinez les meilleures améliorations
- Documentez vos résultats dans RESULTATS_EXPERIMENTATION.md

Bon courage ! 🚀
