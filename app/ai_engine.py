import os
from transformers import pipeline
from pypdf import PdfReader

class LocalSearchEngine:
    def __init__(self):
        # We load a "Question Answering" pipeline.
        # This specific model is fast and optimized for extracting answers.
        print("Loading AI Model... this might take a minute the first time.")
        self.qa_pipeline = pipeline(
            "question-answering", 
            model="distilbert-base-cased-distilled-squad",
            device=-1 # Forces CPU usage
        )
        self.documents = [] # Stores file content

    def ingest_documents(self, uploaded_files):
        """
        Reads text from PDFs and stores it in memory for the AI to read.
        """
        self.documents = []
        count = 0
        
        for file in uploaded_files:
            try:
                reader = PdfReader(file)
                text = ""
                # Limit to first 10 pages to keep it fast on CPU
                for page in reader.pages[:10]:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + " "
                
                if len(text.strip()) > 10:
                    self.documents.append({
                        "name": file.name, 
                        "content": text  # Store full text for the AI to read
                    })
                    count += 1
            except Exception as e:
                print(f"Skipping {file.name}: {e}")
                
        return count

    def search(self, query):
        if not self.documents:
            return []
        
        results = []
        # The AI looks at EVERY document to find the best answer.
        # (Note: For 100+ docs, we would need a smarter filter, but for <10 this is fine)
        for doc in self.documents:
            try:
                # Ask the AI to find the answer in this specific document
                answer = self.qa_pipeline(question=query, context=doc['content'])
                
                # Only keep answers where the AI is somewhat confident (>10% score)
                if answer['score'] > 0.1:
                    results.append({
                        "filename": doc['name'],
                        "score": answer['score'],
                        "answer": answer['answer'], # The specific extracted text
                        "preview": "..." + doc['content'][:150] + "..." # Context
                    })
            except Exception as e:
                print(f"Error processing {doc['name']}: {e}")

        # Sort by confidence (best answer first)
        results.sort(key=lambda x: x['score'], reverse=True)
        return results