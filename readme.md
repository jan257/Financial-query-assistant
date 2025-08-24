# Autonomous Financial Query Assistant (Work in Progress)

This project aims to build an AI-powered Financial Query Assistant using Python, LangChain, Perplexity API, FAISS, RAG pipelines, and FastAPI.

---

## ⚠️ Status

**This project is currently under development and work in progress.**

- Due to lack of access to some APIs (notably Perplexity API), full integration and complete functionality are pending.
- Core components like document storage with FAISS, document processing, and API scaffolding have been implemented.
- Retrieval Augmented Generation (RAG) pipeline structure is in place.
- Perplexity API client and query processing logic are coded but require valid API access for live testing and fine-tuning.
- FastAPI server with query endpoints is functional for local testing with limited data.

---

## 🚀 Features Planned / In Progress

- **Real-time financial data retrieval** via Perplexity API as the LLM backend.
- **Similarity-based document retrieval** with FAISS vector database.
- **RAG pipeline** combining retrieval and generation for robust answers.
- **Document ingestion and chunking** for building a knowledge base.
- **RESTful API** built with FastAPI for easy integration.
- **Modular and extensible architecture** for future enhancements.

---

## 📂 Current Project Structure

```
financial-query-assistant/
├── README.md 
├── requirements.txt # Python dependencies
├── main.py # Application entry point
├── config/
│ └── settings.py # Configuration and environment settings
├── src/
│ ├── api/ # FastAPI application and routes
│ ├── core/ # RAG Pipeline, vector store, document processors
│ ├── services/ # External API clients (e.g., Perplexity client)
│ └── utils/ # Helper utilities
├── data/ # Documents and embeddings storage
├── tests/ # Unit and integration tests
└── docs/ # Project documentation

```
---

## ⚙️ Setup Instructions

1. Clone the repository  
2. Create and activate a Python virtual environment  
3. Install dependencies from `requirements.txt`  
4. Create a `.env` file with API keys (e.g., `PERPLEXITY_API_KEY`)  
5. Run the FastAPI server locally using `python main.py`  
6. Use the API endpoints documented at `/docs` for testing queries  

> Note: Full API functionality requires valid Perplexity API access.

---

## 🔧 Development Notes

- The project currently supports adding documents manually to the vector store.
- Query endpoint returns fallback answers when context or API access is missing.
- Extensive debugging and error handling is in place for graceful failure without API.
- Modularized to allow easy swapping of LLM providers and data sources.

---

## Future Work

- Obtain API access to Perplexity and fully test LLM integration.
- Enhance document ingestion and automatic embedding storage.
- Expand test coverage and add CI/CD support.
- Add frontend interface for easier user interaction.
- Explore caching and rate limiting for API usage optimization.

---

## Contact & Contribution

Feel free to raise issues or pull requests to collaborate on this project.

---

*Built with ❤️ to learn and explore AI-powered financial assistants.*


