"""
Executes 5 demo queries that showcase different strengths of hybrid search.
"""

import nltk

from config import DOCS_DIR, BANNER
from hybrid_engine import HybridSearchEngine


def main():
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
    nltk.download("stopwords", quiet=True)

    engine = HybridSearchEngine()
    engine.build_index(DOCS_DIR)

    queries = [
        # 1. Exact keyword match -- keyword leg shines here.
        #    "AppDXHelper.exe" is a precise filename; embeddings dilute it.
        "AppDXHelper.exe",

        # 2. Vocabulary mismatch -- vector leg shines here.
        #    Zero keyword overlap with docs that say "uninstall".
        "How do I remove the monitoring software from my computer?",

        # 3. Specific procedural question -- hybrid catches both signals.
        "How do I enable debug logging for the ControlUp agent?",

        # 4. Broad conceptual question -- vector + reranker do the heavy lifting.
        "What steps are needed to set up browser monitoring on Windows?",

        # 5. Mixed: has a keyword ("registry") + conceptual intent.
        "What registry keys does the browser extension configure?",
    ]

    for i, query in enumerate(queries, 1):
        print(f"\n\n{'*' * 80}")
        print(f"  DEMO QUERY {i} of {len(queries)}")
        print(f"{'*' * 80}")
        engine.search(query)

        if i < len(queries):
            input(f"\n  >>> Press Enter for the next query ({i+1}/{len(queries)})... ")

    print(f"\n\n{BANNER}")
    print("  ALL QUERIES COMPLETE")
    print(BANNER)
    print("  What you just saw is exactly what Azure AI Search does behind its API:")
    print("    1. Language analyzer processed your query (tokenize -> stem -> stop words)")
    print("    2. BM25 scored keyword matches in the inverted index")
    print("    3. Cosine similarity found semantically similar chunks via embeddings")
    print("    4. Reciprocal Rank Fusion merged both result sets by rank position")
    print("    5. A cross-encoder reranked the top results using reading comprehension")
    print()
    print("  Try changing the queries or adding your own to see how the pipeline behaves!")
    print()


if __name__ == "__main__":
    main()
