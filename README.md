# RAG_Specialist App with Streamlit

A production-ready Retrieval-Augmented Generation application built with Streamlit, FAISS, and OpenAI. This demo showcases a complete pipeline for document ingestion, semantic search, and context-aware LLM responses with specialized domain prompts.

## Features

### Core Capabilities
* Document Ingestion: Automatically processes and chunks documents from a specified folder
* FAISS Vector Database: Fast similarity search using Facebook's FAISS library
* Semantic Retrieval: Retrieves relevant document chunks using Gemini embeddings
* Domain Specialization: Multiple system prompts for different assistant behaviors (e.g., Technical Expert, Friendly Assistant)
* LLM Integration: Seamless integration with Gemini models ("gemini-2.5-flash", "gemini-3.5-flash-lite")

### Optimization Controls
* Configurable chunk size and overlap for document splitting
* Adjustable top-k retrieval parameters
* Model selection for cost vs. quality tradeoffs
* Prompt caching for improved performance
* Real-time parameter adjustments via sidebar controls

### Security
* Multi-source API key management (Streamlit Secrets, Environment Variables, Session State)
* Secure password input fields
* Support for Streamlit Cloud deployment

## Project Structure

rag-streamlit-demo/
├── app.py                   # Main Streamlit application
├── auth.py                  # API key management utilities
├── requirements.txt         # Python dependencies
├── data/
│   ├── docs/                # Source documents (TXT, PDF)
│   │   ├── company_policies.txt
│   │   └── tech_docs.txt
│   └── faiss_db/            # FAISS index storage
│       ├── demo_docs_index.faiss
│       └── demo_docs_metadata.json
└── rag/                     # RAG pipeline modules
    ├── ingest.py            # Document ingestion & chunking
    ├── retrieve.py          # FAISS retrieval & embedding
    ├── prompts.py           # System prompts for different domains
    ├── utils.py             # Helper utilities
    └── __pycache__/
