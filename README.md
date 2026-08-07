# 🎓 NoticeSenseAI

**AI-Powered College Circular & Deadline Assistant using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG)**

---

## 📌 Project Overview

NoticeSenseAI is an intelligent document question-answering system that helps students quickly retrieve information from college notices and circulars. Instead of manually searching through multiple PDF documents, users can upload notices and ask questions in natural language. The application retrieves the most relevant information using Retrieval-Augmented Generation (RAG) and generates accurate responses using a Large Language Model.

This project was developed as a Major Project for the **Large Language Models (LLMs) & Retrieval-Augmented Generation (RAG)** course.

---

## 🎯 Problem Statement

Educational institutions publish numerous notices related to admissions, examinations, interviews, scholarships, fee payments, and academic activities. Students often spend considerable time locating relevant information from multiple documents.

NoticeSenseAI addresses this challenge by enabling users to upload college notices and interact with them through a conversational interface, providing accurate answers grounded in the uploaded documents.

---

## 🎯 Objectives

- Build an end-to-end Retrieval-Augmented Generation (RAG) application.
- Enable intelligent question answering over uploaded PDF notices.
- Reduce manual searching through lengthy documents.
- Demonstrate the practical implementation of LLMs with vector databases.
- Provide an intuitive and user-friendly Streamlit interface.

---

# ✨ Features

- 📄 Upload one or more PDF notices
- 🤖 Ask questions in natural language
- 📚 Retrieval-Augmented Generation (RAG) pipeline
- 🔍 Semantic document retrieval
- 💬 AI-generated contextual responses
- 📑 Source document references
- 📝 Conversation history
- ⬇ Download AI response
- 🗑 Clear conversation
- 🎨 Interactive Streamlit interface

---

# 🛠 Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Framework | Streamlit |
| LLM Framework | LangChain |
| Large Language Model | Llama 3.1 8B Instant (Groq) |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Document Loader | PyPDFLoader |
| Text Splitter | RecursiveCharacterTextSplitter |
| Environment Variables | python-dotenv |

---

# 🏗 System Architecture

```
                 PDF Notices
                      │
                      ▼
              Document Loader
                      │
                      ▼
              Text Extraction
                      │
                      ▼
                 Chunking
                      │
                      ▼
          Embedding Generation
                      │
                      ▼
               Chroma Vector DB
                      │
                      ▼
                 Retriever
                      │
                      ▼
              Prompt Template
                      │
                      ▼
           Llama 3.1 (Groq API)
                      │
                      ▼
            AI Generated Response
```

---

# 📂 Project Structure

```
NoticeSenseAI/
│
├── assets/
│   └── screenshots/
│
├── data/
│   └── notices/
│
├── utils/
│   ├── loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── rag_pipeline.py
│   ├── prompts.py
│   ├── llm.py
│   └── metadata.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Working Pipeline

1. Upload PDF notices.
2. Extract text from the uploaded documents.
3. Split text into manageable chunks.
4. Generate embeddings using the selected embedding model.
5. Store embeddings in ChromaDB.
6. Retrieve the most relevant document chunks based on the user query.
7. Construct a prompt using the retrieved context.
8. Generate a response using the Llama 3.1 model.
9. Display the response along with the relevant source documents.

---

# 📊 Sample Questions

- What documents are required for MCA admission?
- Is Aadhaar Card required?
- What is the admission fee?
- When is the interview?
- What documents should I carry for the interview?
- Where will the interview be conducted?
- Summarize this notice.

---

# ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/NoticeSenseAI.git
cd NoticeSenseAI
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📸 Application Screenshots

Add screenshots in the `assets/screenshots` folder.

Example:

- Home Page
- Upload PDF
- AI Response
- Source Documents
- Conversation History

---

# 📈 Future Scope

- Support additional document formats (DOCX, TXT, HTML)
- OCR support for scanned documents
- Multilingual question answering
- Voice-based interaction
- Deadline reminders and notifications
- Cloud deployment with persistent storage

---

# 👨‍💻 Author

**Rajasee Kumbhar**

Master of Computer Applications (MCA)

SNDT Women's University

---

# 📄 License

This project was developed for educational and academic purposes.