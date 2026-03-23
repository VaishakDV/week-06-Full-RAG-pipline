import fitz
import chromadb
from sentence_transformers import SentenceTransformer


class Ingester:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def extract_text(self, pdf_path):
        doc = fitz.open(pdf_path)
        pages = []
        for page_num, page in enumerate(doc):
            text = page.get_text()
            if text.strip():
                pages.append({
                    "text": text,
                    "page": page_num + 1
                })
        doc.close()
        return pages

    def chunk_text(self, text, chunk_size=200, overlap=50):
        words = text.split()
        chunks = []
        i = 0
        while i < len(words):
            chunk = words[i:i + chunk_size]
            chunks.append(" ".join(chunk))
            i += chunk_size - overlap
        return chunks

    def ingest(self, pdf_path):
        print(f"\nIngesting: {pdf_path}")
        pages = self.extract_text(pdf_path)
        print(f"Extracted {len(pages)} pages")

        total_chunks = 0
        for page_data in pages:
            chunks = self.chunk_text(page_data["text"])
            for i, chunk in enumerate(chunks):
                embedding = self.model.encode(chunk).tolist()
                chunk_id = f"{pdf_path}_p{page_data['page']}_c{i}"
                self.collection.add(
                    ids=[chunk_id],
                    embeddings=[embedding],
                    documents=[chunk],
                    metadatas=[{
                        "source": pdf_path,
                        "page": page_data["page"]
                    }]
                )
                total_chunks += 1

        print(f"Stored {total_chunks} chunks in ChromaDB")
        return total_chunks