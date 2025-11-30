from src_rag import evaluate

# Run avec chunk_size = 256
evaluate.run_evaluate_retrieval({"model": {"chunk_size": 256}})

# Run avec chunk_size = 512
evaluate.run_evaluate_retrieval({"model": {"chunk_size": 512}})

# Run avec chunk_size = 1024
evaluate.run_evaluate_reply({"model": {"chunk_size": 1024}})