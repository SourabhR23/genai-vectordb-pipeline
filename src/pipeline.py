# src/pipeline.py (core orchestration)
import os, json, glob
from loaders import load_csv, load_docx, load_txt, normalize_text, detect_language
from chunker import chunk_text

RAW_DIR = "data/raw"
OUT_FILE = "data/processed/clean.jsonl"
os.makedirs("data/processed", exist_ok=True)

def gather_loaders(raw_dir=RAW_DIR):
    docs=[]
    for p in glob.glob(os.path.join(raw_dir,"*.csv")):
        docs += load_csv(p)
    for p in glob.glob(os.path.join(raw_dir,"*.txt")):
        docs += load_txt(p)
    for p in glob.glob(os.path.join(raw_dir,"*.docx")):
        docs += load_docx(p)
    # add pdf loader similarly if installed
    return docs

def dedupe(docs):
    seen=set(); out=[]
    for d in docs:
        t = normalize_text(d['text'])
        if t in seen: continue
        seen.add(t)
        d['text']=t
        out.append(d)
    return out

def run_pipeline():
    docs = gather_loaders()
    print(f"[INFO] Loaded {len(docs)} raw docs")
    docs = dedupe(docs)
    print(f"[INFO] Deduped -> {len(docs)} docs")
    with open(OUT_FILE, 'w', encoding='utf-8') as fw:
        total_chunks=0
        for d in docs:
            lang = detect_language(d['text'])
            chunks = chunk_text(d['text'])
            for ci,chunk in enumerate(chunks):
                rec = {
                    "id": f"{d['id']}_chunk_{ci}",
                    "source": d['source'],
                    "lang": lang,
                    "text": chunk,
                    "tokens": len(chunk.split())  # approx
                }
                fw.write(json.dumps(rec, ensure_ascii=False) + "\n")
                total_chunks += 1
    print(f"[INFO] Chunked into {total_chunks} chunks -> {OUT_FILE}")

if __name__=="__main__":
    run_pipeline()
