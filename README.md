# SHL Assessment Recommendation System

## Overview
This project is an AI-powered recommendation engine designed to help recruiters find specific SHL assessments based on natural language queries or job descriptions (JDs). It uses a **Retrieval-Augmented Generation (RAG)** architecture to solve the problem of finding relevant tests without relying on exact keyword matches.

## Key Features
* **Semantic Search:** Uses vector embeddings (`all-MiniLM-L6-v2`) to understand the context of a query (e.g., balancing technical skills with behavioral traits).
* **Specific Recommendations:** Filters for individual assessment solutions rather than generic category pages.
* **RAG Pipeline:**
    * **Scraper:** Extracts data from the SHL catalog.
    * **Vector DB:** ChromaDB stores and indexes the data.
    * **API:** FastAPI serves the recommendations.

## Tech Stack
* **Language:** Python 3.11
* **Framework:** FastAPI
* **Database:** ChromaDB (Vector Store)
* **ML Libraries:** LangChain, HuggingFace Sentence Transformers
* **Tools:** BeautifulSoup (Scraping), Ngrok (Deployment)

## Setup Instructions
1.  Clone the repository:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/SHL-GenAI-Assignment.git](https://github.com/YOUR_USERNAME/SHL-GenAI-Assignment.git)
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the API:
    ```bash
    python main.py
    ```
4.  Access the API documentation at `http://127.0.0.1:8000/docs`.

## Project Structure
* `main.py`: The API entry point.
* `engine.py`: The core RAG logic and vector database management.
* `shl_data.csv`: The dataset of specific SHL assessments.
* `requirements.txt`: List of dependencies.