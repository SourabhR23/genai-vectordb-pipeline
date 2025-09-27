# src/evaluate_faiss.py
import json, time
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")
print("[INFO] Model loaded")

# --- Load FAISS index ---
index = faiss.read_index("data/index/faiss_index.index")  # your saved FAISS index

# --- Load your metadata mapping (id -> record) ---
id_map = {}
with open("data/index/metadata.jsonl", "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        meta = json.loads(line.strip())
        id_map[idx] = meta

id_lookup = {idx: meta["id"] for idx, meta in id_map.items()}

# --- Queries: list of (query_text, [expected_doc_ids]) ---
queries = [
    ("how was the flight?", ["doc_0014_chunk_0"]),
    ("बस में सफर", ["doc_0010_chunk_0"]),
    # add 30+ queries here
]

# --- Embed queries with the same model you used for indexing ---
q_embeds = [model.encode(q) for q, _ in queries]   # shape: (N, dim)

def query_topk_faiss(vec, k=10):
    # vec must be 2D for FAISS (1, dim)
    D, I = index.search(vec.reshape(1, -1).astype("float32"), k)
    return [id_lookup[i] for i in I[0] if i in id_lookup]  # map back to doc ids

# --- Evaluate Recall@10 and MRR@10 ---
recalls, mrrs = [], []

for (qtext, expected), qvec in zip(queries, q_embeds):
    res_ids = query_topk_faiss(qvec, k=10)
    found = False
    rr = 0
    for idx, hitid in enumerate(res_ids):
        if hitid in expected:
            found = True
            rr = 1.0 / (idx + 1)
            break
    recalls.append(1 if found else 0)
    mrrs.append(rr)

print("Recall@10:", sum(recalls) / len(recalls))
print("MRR@10:", sum(mrrs) / len(mrrs))
