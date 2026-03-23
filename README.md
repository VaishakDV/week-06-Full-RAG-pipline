# Week 06 - RAG Pipeline

A complete Retrieval Augmented Generation system that answers
questions from your own PDF documents with cited sources.

## What it does
- Ingests PDF files and extracts text page by page
- Chunks text with overlap and stores embeddings in ChromaDB
- Retrieves relevant chunks using semantic similarity
- Generates cited answers using Claude — grounded in your documents
- Refuses to answer when information isn't in the documents

## What I learned
- Full RAG pipeline: ingest → chunk → embed → store → retrieve → generate
- PyMuPDF for PDF text extraction
- Persistent ChromaDB storage across sessions
- Prompt design for anti-hallucination
- Making Claude cite sources with page numbers
- Difference between image-based and text-based PDFs

## How to run
1. Clone the repo
2. Create virtual environment and activate it
3. pip install anthropic python-dotenv chromadb sentence-transformers pymupdf
4. Create .env with your ANTHROPIC_API_KEY
5. python main.py
6. Choose option 1 to ingest a PDF
7. Choose option 2 to ask questions
