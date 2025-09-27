import tiktoken

def tokens_for_text(text, model="gpt-4o-mini"):
    enc = tiktoken.get_encoding("cl100k_base")  # general
    return len(enc.encode(text))

def chunk_text(text, min_tokens=250, max_tokens=400, overlap=50):
    enc = tiktoken.get_encoding("cl100k_base")
    token_ids = enc.encode(text)
    chunks=[]
    i=0
    L=len(token_ids)
    while i < L:
        end = min(i+max_tokens, L)
        chunk_ids = token_ids[i:end]
        chunk_text = enc.decode(chunk_ids)
        chunks.append(chunk_text)
        if end==L:
            break
        i = end - overlap
    return chunks
