# 🎓 NoticeSenseAI

## AI-Powered College Circular & Deadline Assistant using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG)

NoticeSenseAI is a web-based application that enables users to interact with college notices using natural language queries. Instead of manually searching through multiple PDF documents, users can upload notices and ask questions related to admissions, interviews, examinations, fees, and other academic information. The application retrieves the most relevant content from the uploaded documents and generates responses based on that information.

This project was developed as a Major Project for the **Large Language Models (LLMs) & Retrieval-Augmented Generation (RAG)** course.

---

# 📌 Problem Statement

Educational institutions regularly publish notices related to admissions, examinations, interviews, scholarships, fee payments, and various academic activities. As the number of notices increases, it becomes difficult for students to quickly locate the required information.

NoticeSenseAI simplifies this process by allowing users to upload college notices and retrieve information through a question-answering interface without manually searching each document.

---

# 🎯 Objectives

- Develop an end-to-end Retrieval-Augmented Generation (RAG) application.
- Enable natural language question answering over PDF notices.
- Reduce the time required to search information from multiple documents.
- Demonstrate the practical implementation of LLMs with vector databases.
- Provide an easy-to-use web interface using Streamlit.

---

# 📂 Dataset

The application uses college notice documents in PDF format.

Sample documents included in this repository:

- MCA Admission Documents
- Interview Schedule Notice

The uploaded PDF documents are processed, divided into text chunks, converted into embeddings, and stored in a Chroma vector database for semantic retrieval.

---

# ✨ Features

- Upload one or more PDF notices
- Ask questions using natural language
- Retrieval-Augmented Generation (RAG) pipeline
- Semantic search using vector embeddings
- Context-aware response generation
- Source document display
- Conversation history
- Download generated responses
- Clear conversation option
- User-friendly Streamlit interface

---

# 🛠 Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| User Interface | Streamlit |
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
               Generated Response
```

---

# ⚙️ Working Pipeline

1. Upload PDF notices.
2. Extract text from the uploaded documents.
3. Split the extracted text into smaller chunks.
4. Generate embeddings using the embedding model.
5. Store embeddings in ChromaDB.
6. Retrieve relevant document chunks for the user's query.
7. Construct a prompt using the retrieved context.
8. Generate a response using the Llama 3.1 model.
9. Display the response along with the source document information.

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
│   ├── __init__.py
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

# 📊 Sample Questions

- What documents are required for MCA admission?
- What is the admission fee?
- Is Aadhaar Card required?
- When is the interview?
- What documents should I carry for the interview?
- Where will the interview be conducted?
- Summarize this notice.

---

# 📈 Output

The application allows users to upload college notice documents and ask questions in natural language. Based on the retrieved document content, the application generates responses and displays the corresponding source document details.

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/rajc01/NoticeSenseAI.git
cd NoticeSenseAI
```

## Create a Virtual Environment

```bash
python -m venv venv
```

## Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure Environment Variables

Create a `.env` file in the project root.

```text
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📸 Application Screenshots

## 1. Home Page

![Home Page](assets/screenshots/01%20Homepage.png)

---

## 2. Upload College Notices

![Notice Upload](assets/screenshots/02%20Notice%20uploading.png)

---

## 3. Admission Query

![Admission Query](assets/screenshots/03%20Admission%20query.png)

---

## 4. Interview Query

![Interview Query](assets/screenshots/04%20Interview%20Query.png)

---

## 5. Source Documents

![Source Documents](assets/screenshots/05%20Source%20documents.png)

---

## 6. Conversation History

![Conversation History](assets/screenshots/06%20Conversation%20history.png)

---

## 7. Extended Conversation History

![Conversation History 2](assets/screenshots/07%20conversation%20history%202.png)

---

## 8. Download Response

![Download Response](assets/screenshots/08%20download%20response.png)

---

## 9. Downloaded Response

![Downloaded Response 1](assets/screenshots/09%20download%20response%201.png)

---

## 10. Downloaded Response (Text File)

![Downloaded Response 2](assets/screenshots/10%20download%20response%202.png)

---

## 11. Complete Application

![Complete Application](assets/screenshots/11%20Complete%20Application.png)


---

## 🔮 Future Scope

- Support additional document formats such as DOCX, TXT, and HTML.
- Integrate OCR for scanned PDF documents.
- Add multilingual question answering.
- Support voice-based interaction.
- Integrate calendar reminders for important academic deadlines.
- Deploy with persistent cloud storage for uploaded documents.

---

# 👨‍💻 Author

**Rajasee Kumbhar**

Master of Computer Applications (MCA)

P.G. Department of Computer Science

SNDT Women's University

---

# 📄 License

This project has been developed for educational and academic purposes.