# AI Research & Decision Intelligence Platform

An enterprise-grade Multi-Agent Retrieval-Augmented Generation (RAG) platform built using LangChain, LangGraph, Azure OpenAI, ChromaDB, HuggingFace Embeddings, and Streamlit.

This platform enables intelligent document analysis, AI-powered research workflows, contextual retrieval, adaptive response generation, and automated research reporting.

---

# Features

## Multi-Agent AI Workflow
The project uses a LangGraph-based multi-agent architecture where different AI agents perform specialized tasks.

### Available Agents

| Agent | Responsibility |
|---|---|
| Planner Agent | Breaks the user query into actionable research steps |
| Retrieval Agent | Retrieves relevant document chunks from ChromaDB |
| Analysis Agent | Analyzes retrieved content and generates insights |
| Validation Agent | Validates whether generated response is supported by document context |
| Report Agent | Generates final concise answer or detailed report |

---

## Retrieval-Augmented Generation (RAG)
- Uses vector embeddings for semantic document retrieval
- Retrieves only relevant document chunks
- Generates contextual responses grounded to uploaded documents

---

## Multi-Format Document Support
Supports:
- PDF
- DOCX
- TXT

---

## Intelligent Document Processing
- PDF extraction using PyPDF2
- DOCX parsing using python-docx
- OCR fallback using Azure Document Intelligence

---

## Adaptive Response Generation
The system dynamically generates:
- Short responses
- Summaries
- Detailed research reports

based on user query type.

---

## ChromaDB Vector Storage
- Stores embeddings in persistent vector database
- Uses isolated collections for each uploaded document
- Prevents vector mixing between documents

---

## Enterprise Logging System
- Session-based logging
- Query execution tracking
- Error logging
- Agent execution monitoring
- Separate log file for each application session

---

## Streamlit-Based User Interface
- Upload documents
- Ask research questions
- Generate reports
- View AI-generated insights
- Simple and interactive UI

---

# Project Structure

```text
ai-research-platform/
│
├── apps/
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── retrieval_agent.py
│   │   ├── analysis_agent.py
│   │   ├── validation_agent.py
│   │   └── report_agent.py
│   │
│   ├── workflows/
│   │   └── research_workflow.py
│   │
│   ├── services/
│   │   ├── openai_service.py
│   │   ├── embedding_service.py
│   │   ├── chroma_service.py
│   │   └── document_service.py
│   │
│   ├── prompts/
│   │   └── prompts.py
│   │
│   ├── utils/
│   │   ├── helper.py
│   │   ├── query_classifier.py
│   │   └── query_validator.py
│   │
│   ├── logs/
│   │
│   ├── logging_config.py
│   ├── config.py
│   └── main.py
│
├── uploads/
├── chroma_db/
├── requirements.txt
├── .env
└── README.md
```

---

# Architecture

```text
Document Upload
       ↓
Text Extraction
       ↓
Chunking
       ↓
Embedding Generation
       ↓
ChromaDB Vector Storage
       ↓
User Query
       ↓
LangGraph Workflow
       ↓
Planner Agent
       ↓
Retrieval Agent
       ↓
Analysis Agent
       ↓
Validation Agent
       ↓
Report Agent
       ↓
Final Response
```

---

# Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| LangChain | LLM Orchestration |
| LangGraph | Multi-Agent Workflow |
| Azure OpenAI | Large Language Model |
| HuggingFace Embeddings | Embedding Generation |
| ChromaDB | Vector Database |
| Azure Document Intelligence | OCR and Document Analysis |
| Streamlit | Frontend User Interface |
| PyPDF2 | PDF Text Extraction |
| python-docx | DOCX Processing |

---

# Prerequisites

Before running the project, ensure the following are available:

## Required Accounts and Keys

### Azure OpenAI
Required:
- API Key
- Endpoint
- API Version
- Deployment Name

### Azure Document Intelligence
Required:
- Endpoint
- API Key

---

# Hardware Requirements

| Requirement | Minimum |
|---|---|
| RAM | 8 GB |
| Storage | 5 GB Free Space |
| Processor | Intel i5 / Ryzen 5 or higher |
| Internet | Required |
| Python Version | Python 3.10+ |

Recommended:
- 16 GB RAM for smoother embedding generation

---

# Installation Guide

## Step 1 — Clone Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

---

## Step 2 — Navigate to Project

```bash
cd ai-research-platform
```

---

## Step 3 — Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 4 — Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Step 5 — Install Requirements

```bash
pip install -r requirements.txt
```

---

# Required Package Installation Commands

If any packages are missing, install manually using:

```bash
pip install streamlit
```

```bash
pip install langchain
```

```bash
pip install langgraph
```

```bash
pip install langchain-openai
```

```bash
pip install langchain-chroma
```

```bash
pip install chromadb
```

```bash
pip install langchain-huggingface
```

```bash
pip install sentence-transformers
```

```bash
pip install transformers
```

```bash
pip install torch torchvision
```

```bash
pip install PyPDF2
```

```bash
pip install python-docx
```

```bash
pip install azure-ai-formrecognizer
```

```bash
pip install python-dotenv
```

---

# Environment Variables

Create a `.env` file in the project root.

Add the following:

```env
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_VERSION=
AZURE_OPENAI_CHAT_DEPLOYMENT=

AZURE_DOC_INTELLIGENCE_ENDPOINT=
AZURE_DOC_INTELLIGENCE_KEY=
```

---

# Running the Application

Run the application using:

```bash
streamlit run apps/main.py
```

---

# Sample Queries

## Simple Queries
- What is the document about?
- Give short summary
- What are the key risks?

## Research Queries
- Analyze AI trends discussed in the document
- Generate detailed research report
- Analyze healthcare recommendations

---

# Logging System

The application automatically creates:
- session logs
- query logs
- workflow execution logs
- error logs

Log files are stored in:

```text
apps/logs/
```

---

# Troubleshooting

## 1. Incorrect API Key Error

### Error
```text
Incorrect API key provided
```

### Solution
Ensure:
- correct Azure OpenAI API key
- correct endpoint
- correct deployment name
- correct API version

---

## 2. ChromaDB Permission Error

### Error
```text
PermissionError: WinError 32
```

### Solution
- Close running Streamlit sessions
- Restart terminal
- Avoid manually deleting ChromaDB files

---

## 3. DOCX Upload Not Working

### Solution
Install:

```bash
pip install python-docx
```

---

## 4. PDF Extraction Failure

### Solution
Install:

```bash
pip install PyPDF2
```

If scanned PDF fails:
- Azure OCR fallback will automatically run

---

## 5. HuggingFace / Torch Errors

### Solution
Install:

```bash
pip install torch torchvision
```

---

## 6. Streamlit Not Found

### Solution
Install:

```bash
pip install streamlit
```

---

# Future Enhancements

Potential future improvements:

- Conversational memory
- Multi-document comparison
- Source citations
- Streaming AI responses
- PDF/DOCX report export
- Agent execution visualization
- Authentication system
- Chat history persistence
- Cloud deployment

---

# License

This project is open-source and free to use for:
- educational purposes
- learning
- research
- personal projects

Commercial usage should include proper modifications and security validations.

MIT License.

---

# Author

Developed as an enterprise-style Multi-Agent AI Research Platform using LangChain, LangGraph, Azure OpenAI, and ChromaDB.

