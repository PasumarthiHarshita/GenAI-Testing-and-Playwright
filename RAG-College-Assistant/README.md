# RAG-Based College Assistant

## Overview

The **RAG-Based College Assistant** is an AI-powered application that helps students get answers to their college-related questions using uploaded documents.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate clear answers using Google's Gemini AI model.

Students can upload PDF, TXT, and DOCX files and ask questions based on their content.

## Features

- Upload multiple PDF, TXT, and DOCX documents.
- Extract text from uploaded documents.
- Split documents into smaller text chunks.
- Generate vector embeddings using Sentence Transformers.
- Store document embeddings in ChromaDB.
- Retrieve relevant information based on student questions.
- Generate answers using Google Gemini AI.
- Display answers along with source document names.
- Interactive web interface built with Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| LangChain | RAG pipeline development |
| Google Gemini | AI-powered answer generation |
| HuggingFace | Text embedding generation |
| Sentence Transformers | Semantic embeddings |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| Python-DOCX | DOCX document extraction |
| python-dotenv | Environment variable management |

## Project Workflow

```mermaid
flowchart TD
    A([Student]) --> B[Open College Assistant]
    B --> C[Upload College Documents]
    C --> D[Extract Text from PDF, TXT or DOCX]
    D --> E[Split Text into Chunks]
    E --> F[Generate Embeddings]
    F --> G[(ChromaDB Vector Database)]
    G --> H[Student Enters a Question]
    H --> I[Retrieve Relevant Document Chunks]
    I --> J[Gemini AI Generates Answer]
    J --> K[Display Answer and Sources]
```

## Project Structure

```text
RAG-College-Assistant/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── document_loader.py
│   ├── ingest.py
│   └── rag_pipeline.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PasumarthiHarshita/GenAI-Testing-and-Playwright.git
```

### 2. Navigate to the Project Folder

```bash
cd GenAI-Testing-and-Playwright/RAG-College-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_google_api_key` with your actual API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Run the Application

```bash
python -m streamlit run app/main.py
```

The application will open in your browser.

## How to Use

1. Start the Streamlit application.
2. Upload your college documents (PDF, TXT, or DOCX).
3. Allow the application to process the uploaded documents.
4. Enter a college-related question in the chat interface.
5. The system retrieves relevant information from the uploaded documents.
6. Gemini AI generates an answer based on the retrieved context.
7. View the answer and its source documents.

## RAG Architecture

The application follows a Retrieval-Augmented Generation architecture:

- **Document Loading:** Reads and extracts content from uploaded documents.
- **Text Splitting:** Divides large documents into smaller chunks.
- **Embedding Generation:** Converts text chunks into numerical vectors.
- **Vector Storage:** Stores embeddings in ChromaDB.
- **Retrieval:** Finds relevant document chunks based on the student's question.
- **Answer Generation:** Uses Gemini AI to generate answers from the retrieved context.

## Future Enhancements

- Add conversation history.
- Support more document formats.
- Improve source citations with page numbers.
- Add user authentication.
- Improve document management and deletion.
- Deploy the application online.

## Author

**Harshita**

## License

This project is developed for educational and learning purposes.