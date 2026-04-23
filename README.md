# azure_ai_search

A local, from-scratch simulation of the full **Azure AI Search Hybrid Search** pipeline — keyword search (BM25) + vector search (embeddings) merged with Reciprocal Rank Fusion, then reranked by a cross-encoder.

Uses the markdown files in `files_converted/` as the embedded document database.

## Pipeline

| Phase | Stage                  | What it does                                              |
|-------|------------------------|-----------------------------------------------------------|
| 1     | Document Ingestion     | Load `.md` files from `files_converted/`                  |
| 2     | Chunking               | Split docs into section-level passages                    |
| 3     | Full-Text Indexing     | Tokenize, stem, remove stop words, build inverted index   |
| 4     | BM25 Scoring           | Rank by keyword relevance (L1 keyword leg)                |
| 5     | Vector Indexing        | Generate embeddings for each chunk                        |
| 6     | Vector Search          | Cosine similarity nearest neighbors (L1 vector leg)       |
| 7     | Hybrid Merge (RRF)     | Reciprocal Rank Fusion combines both legs                 |
| 8     | Semantic Reranking     | Cross-encoder reranks top results (L2)                    |

## Requirements

- Python **3.10 – 3.14**
- ~2 GB disk for the sentence-transformer and cross-encoder models on first run
- Internet connection on first run (to download NLTK data and HuggingFace models)

## Setup

From the `azure_ai_search/` folder:

```bash
python -m venv .venv
source .venv/bin/activate          # on Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Run

From **inside** the `azure_ai_search/` folder:

```bash
python __main__.py
```

Or from the **parent** folder (treating it as a package):

```bash
cd ..
python -m azure_ai_search
```

The demo runs 5 preset queries that highlight the different strengths of hybrid search (exact keyword, vocabulary mismatch, procedural, conceptual, mixed). Press **Enter** between queries to advance.

## Customize

- **Add your own documents** → drop `.md` files into `files_converted/`
- **Try new queries** → edit the `queries` list in `__main__.py`
- **Tune the pipeline** → adjust BM25 / RRF / top-K constants in `config.py`
