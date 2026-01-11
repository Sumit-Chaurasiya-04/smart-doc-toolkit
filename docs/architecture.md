# 🏗️ Architecture

1. **Frontend:** Streamlit (Python-based web UI).
2. **Logic Layer:** Pure Python functions for PDF manipulation.
3. **AI Layer:** `sentence-transformers` for vector embeddings, stored in temporary RAM using `FAISS`.
4. **Data:** Metadata extracted to Pandas, exported to CSV.

**Model Swapping:**
To change the AI model, edit `app/ai_engine.py` line 10:
`self.model = SentenceTransformer('your-new-model-name')`