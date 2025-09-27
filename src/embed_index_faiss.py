import numpy as np
import json
import faiss
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")
print("[INFO] Model loaded")

# Load clean.jsonl
records = [json.loads(l) for l in open("data/processed/clean.jsonl", 'r', encoding='utf-8')]
texts = [r['text'] for r in records]
print(f"[INFO] Loaded {len(texts)} chunks for embedding")

# Storing Embeddings in a list
embeddings_list = []
# Storing IDs and text data in a list
meta = []

for idx, chunk in enumerate(texts):
    vec = model.encode(chunk)
    embeddings_list.append(vec.astype('float32'))

    meta.append({"id": idx, "text": chunk})
print(f"[INFO] Generated {len(embeddings_list)} embeddings")

# Convert list of embeddings to a 2D numpy array
xb = np.vstack(embeddings_list)

# Normalize the embeddings to unit length
faiss.normalize_L2(xb)

# Get the dimension of the embeddings
d = xb.shape[1]

# Create the index of dimension which your embeddings model has
index = faiss.IndexFlatIP(d)

# Add the data inside faiss index
index.add(xb)
print(f"[INFO] Total vectors in the index: {index.ntotal}")

# Save the index to disk
faiss.write_index(index, "data/index/faiss_index.index")

# Save the metadata to a JSON file
with open("data/index/metadata.jsonl","w",encoding='utf-8') as fw:
    for r in records:
        fw.write(json.dumps({"id":r["id"],"source":r["source"],"lang":r["lang"]}, ensure_ascii=False) + "\n")
print("[INFO] Saved the index and metadata")