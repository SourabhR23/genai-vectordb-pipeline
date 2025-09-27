# src/loaders.py
import pandas as pd
from langdetect import detect
from docx import Document
import re, os, json

# Load CSV File
def load_csv(path):
    df = pd.read_csv(path, encoding='utf-8')
    return [{"id": row['id'], "text": str(row['text']), "source": path} for _,row in df.iterrows()]

def load_txt(path):
    out=[]
    with open(path, encoding='utf-8') as f:
        for i,line in enumerate(f):
            line=line.strip()
            if line:
                out.append({"id": f"{os.path.basename(path)}_{i}", "text": line, "source": path})
    return out

def load_docx(path):
    doc = Document(path)
    out=[]
    for i,para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if text:
            out.append({"id": f"{os.path.basename(path)}_{i}", "text": text, "source": path})
    return out

def normalize_text(s):
    s = s.replace("\u2019","'")
    s = re.sub(r"\s+", " ", s).strip()
    return s

def detect_language(text):
    try:
        return detect(text)
    except:
        return "unknown"
