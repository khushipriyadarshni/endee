# AI Career Copilot (RAG-based using Endee Principles)

## 📌 Overview

AI Career Copilot is a Retrieval-Augmented Generation (RAG) based system that helps users discover relevant job roles based on their skills and provides insights such as required skills, missing skills, and improvement suggestions.

The system uses vector similarity search to match user queries with job descriptions and generate structured career guidance.

---

## 🚀 Features

- Semantic job search using vector embeddings  
- Retrieval of top matching job roles  
- Skill gap analysis (missing skills detection)  
- Intelligent suggestions based on missing skills  
- Interactive UI using Streamlit  

---

## 🧠 System Architecture

1. User enters skills or query  
2. Query is converted into embeddings using SentenceTransformers  
3. Job descriptions are stored as embeddings in a vector database  
4. FAISS performs similarity search to retrieve top matches  
5. Retrieved results are analyzed to generate:
   - Top job roles  
   - Required skills  
   - Missing skills  
   - Suggestions  

---

## ⚙️ Tech Stack

- Python  
- SentenceTransformers (Embeddings)  
- FAISS (Vector Database)  
- Streamlit (UI)  

---



## 🗂️ Project Structure

`ai-career-copilot/`
- `app.py`: Streamlit UI and application logic.
- `rag_pipeline.py`: Retrieval and generation pipeline.
- `data_loader.py`: Job loading + embedding support.
- `data/jobs.txt`: Sample job descriptions.
- `requirements.txt`: Python dependencies.
- `data/`
- `jobs.txt`: Sample job descriptions


---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/ai-career-copilot.git
cd ai-career-copilot



1) Create/activate a virtual environment:

```bash
python -m venv .venv

# Windows
.\.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

2) Install dependencies:

```bash
pip install -r requirements.txt
```

3) Run the Streamlit app:

```bash
python -m streamlit run app.py
```

4) Open the URL shown in the terminal (usually `http://localhost:8501`).

## 🧠 Vector Database (FAISS) Explained

FAISS is used as an in-memory vector database:

- Each job description is converted into an embedding vector.
- FAISS stores those vectors and supports fast nearest-neighbor search.
- A user query is also embedded; FAISS returns the most similar job vectors.

Those nearest neighbors are used as context for the language model to generate the final answer.

---

## 📝 Notes

- This implementation is intentionally simple and aimed at demonstrating the end-to-end RAG flow.
- For production, consider:
  - Persisting the FAISS index to disk.
  - Using a larger generation model or an API-backed model.
  - Improving prompt engineering for higher quality responses.
