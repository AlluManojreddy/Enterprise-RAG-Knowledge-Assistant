# Enterprise RAG Knowledge Assistant

## Overview

AI-powered enterprise document assistant using Retrieval-Augmented Generation (RAG) for intelligent search and contextual Q&A.

---

## Features

- Document ingestion
- Semantic search
- GPT-4 integration
- Vector embeddings
- FAISS vector database
- FastAPI backend
- Streamlit frontend

---

## Tech Stack

- Python
- FastAPI
- LangChain
- OpenAI
- FAISS
- Streamlit

---

## Workflow

1. Upload documents
2. Generate embeddings
3. Store vectors in FAISS
4. Retrieve relevant chunks
5. Generate AI response

---

## Run Application

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Start FastAPI

```bash
uvicorn app.main:app --reload
```

---

### Run Streamlit

```bash
streamlit run streamlit_app/app.py
```

---

## Example Questions

- What is leave policy?
- How to access VPN?
- Explain remote work policy.


## FINAL PROJECT STRUCTURE
enterprise-rag-knowledge-assistant/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── llm_service.py
│   ├── embedding_service.py
│   ├── retrieval_service.py
│   └── document_loader.py
│
├── data/
│   ├── raw_docs/
│   │   ├── employee_policy.txt
│   │   ├── support_faq.txt
│   │
│   ├── processed/
│   │   ├── cleaned_documents.csv
│   │   ├── chunked_text.csv
│   │   └── embeddings.npy
│
├── notebooks/
│   ├── document_preprocessing.ipynb
│   ├── embedding_experiments.ipynb
│   ├── semantic_search_testing.ipynb
│   └── rag_pipeline_demo.ipynb
│
├── streamlit_app/
│   └── app.py
│
├── docker/
│   └── Dockerfile
│
├── requirements.txt
├── README.md
└── .env