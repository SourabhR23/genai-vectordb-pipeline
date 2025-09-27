# GenAI Bootcamp VectorDB Pipeline

This project provides a simple pipeline for processing, chunking, and indexing multilingual text data for use with vector databases (e.g., FAISS). It supports loading data from CSV, TXT, and DOCX files, chunking text, language detection, and saving processed data in a standardized format.

## Folder Structure

```
data/
  raw/                # Raw input files (CSV, TXT, DOCX)
  processed/          # Cleaned and chunked output files
  index/              # Vector index and metadata
src/
  chunker.py          # Text chunking logic
  loaders.py          # Data loading and normalization
  pipeline.py         # Main pipeline orchestration
  ...                 # Other utilities and scripts
```

## How It Works

1. **Load Data**  
   Raw files from [`data/raw`](data/raw ) are loaded using functions in [`src/loaders.py`](src/loaders.py ).

2. **Normalize & Detect Language**  
   Text is normalized and language is detected using [`normalize_text`](src/loaders.py ) and [`detect_language`](src/loaders.py ).

3. **Chunk Text**  
   Text is split into manageable chunks using [`chunk_text`](src/chunker.py ).

4. **Deduplicate**  
   Duplicate entries are removed for cleaner indexing.

5. **Save Processed Data**  
   Output is saved to [`data/processed/clean.jsonl`](data/processed/clean.jsonl ) in a line-delimited JSON format.

6. **Indexing**  
   Processed data can be indexed using FAISS (see [`embed_index_faiss.py`](src/embed_index_faiss.py )).

## Running the Pipeline

To process raw data and generate cleaned, chunked output:

```sh
python src/pipeline.py
```

## Output Format

Each line in [`data/processed/clean.jsonl`](data/processed/clean.jsonl ) is a JSON object:

```json
{
  "id": "doc_0000_chunk_0",
  "source": "data/raw/generated.csv",
  "lang": "en",
  "text": "The hotel room was clean and well-maintained with great city views.",
  "tokens": 11
}
```

## Customization

- Add new loaders in [`src/loaders.py`](src/loaders.py ) for other file types.
- Adjust chunking logic in [`src/chunker.py`](src/chunker.py ).
- Extend indexing in [`src/embed_index_faiss.py`](src/embed_index_faiss.py ).

## Requirements

- Python 3.10+
- pandas
- langdetect
- python-docx
- faiss (for indexing)

Install dependencies:

```sh
pip install pandas langdetect python-docx faiss-cpu
```

## License

MIT License. See LICENSE for details.

---

**For more details, see the code in [`src/pipeline.py`](src/pipeline.py ) and related modules.**
