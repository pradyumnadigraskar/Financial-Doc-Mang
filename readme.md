<div align="center">

<img src="banner.png" alt="Project Banner" width="100%">

# 📑 FastAPI Financial Document Management 
**Powered by AI Semantic Search & Retrieval-Augmented Generation (RAG)**

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Qdrant](https://img.shields.io/badge/Qdrant-Vector_DB-FF5252?style=flat&logo=qdrant)](https://qdrant.tech/)
[![Gemini AI](https://img.shields.io/badge/Google_Gemini-AI-orange?style=flat)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

</div>

---

## 📖 Overview

The **AI Financial Document Manager** is an enterprise-grade backend application designed to help organizations store, manage, and extract intelligent insights from financial documents (reports, invoices, agreements). 

Instead of relying on simple keyword searches, this system utilizes **Google Gemini** and **LangChain** to generate vector embeddings of document text. These embeddings are stored in a **Qdrant Vector Database**, allowing users to perform highly accurate **Semantic Searches** to instantly find financial insights, risks, and specific clauses across thousands of pages.

---

## ✨ Key Features

* 🔐 **Role-Based Access Control (RBAC):** Secure JWT authentication with specific roles (`Admin`, `Financial Analyst`, `Auditor`, `Client`).
* 🧠 **AI Semantic Search:** Ask natural language questions (e.g., *"What are the risks of a high debt ratio?"*) and retrieve the exact document chunks containing the answer.
* ⚡ **Advanced RAG Pipeline:** Automated PDF text extraction, semantic chunking, and embedding generation using Google's `embedding-001` model.
* 🎯 **LLM Reranking:** Utilizes a dual-stage retrieval process where `gemini-1.5-flash` acts as a cross-encoder to score and rerank vector search results for maximum financial relevance.
* 🗄️ **Dual-Database Architecture:** Relational data (users, document metadata) is stored in **MySQL**, while complex AI embeddings are stored in **Qdrant**.
* 🌐 **Interactive UI:** Includes a lightweight HTML/JS frontend for immediate testing and demonstration.

---

## 🏗️ System Architecture

<div align="center">
<img src="landpg.png" alt="Architecture Diagram">
</div>
<img src="mainpg.png" alt="Architecture Diagram">
</div>

### 1. The Ingestion Pipeline
1. User uploads a PDF document via the API.
2. The file is saved locally, and metadata is stored in **MySQL**.
3. **LangChain** loads the PDF and splits the text into manageable chunks.
4. **Gemini** converts these chunks into dense vector embeddings.
5. Vectors and metadata are stored in the **Qdrant** collection.

### 2. The Retrieval Pipeline
1. User submits a natural language search query.
2. Query is embedded into a vector.
3. **Qdrant** performs a similarity search, returning the top 20 relevant chunks.
4. **Gemini LLM** reranks the top 20 results, scoring them 1-10 based on exact contextual relevance.
5. The top 5 highest-scored insights are returned to the user.

---

## 🛠️ Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Framework** | FastAPI | High-performance async Python web framework |
| **Relational DB** | MySQL & SQLAlchemy | Stores user accounts, RBAC roles, and file metadata |
| **Vector DB** | Qdrant | Stores AI embeddings for ultra-fast semantic search |
| **AI / LLM** | Google Gemini | Generates embeddings and handles advanced reranking |
| **Orchestration** | LangChain | Connects the document loaders, splitters, and models |
| **Frontend** | HTML, CSS, Vanilla JS | Lightweight interface to interact with the APIs |

---

## 🚀 Installation & Setup

### Prerequisites
* Python 3.9+
* MySQL Server (running locally or remotely)
* Qdrant (via Docker or Qdrant Cloud)
* Google Gemini API Key

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/fastapi-financial-docs.git](https://github.com/yourusername/fastapi-financial-docs.git)
cd fastapi-financial-docs