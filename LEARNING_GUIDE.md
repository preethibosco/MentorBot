code
# Academic Chatbot - Complete Learning Guide for Beginners

> **For Undergraduates**: A comprehensive walkthrough of the entire codebase

## Table of Contents
1. [What is This Application?](#what-is-this-application)
2. [Key Concepts You Need to Know](#key-concepts-you-need-to-know)
3. [High-Level Architecture](#high-level-architecture)
4. [Backend Deep Dive](#backend-deep-dive)
5. [Frontend Deep Dive](#frontend-deep-dive)
6. [Complete Application Flow](#complete-application-flow)
7. [How Each Feature Works](#how-each-feature-works)
8. [Learning Resources](#learning-resources)

---

## What is This Application?

### The Big Picture
This is a **RAG (Retrieval-Augmented Generation) Chatbot** for education. Think of it as:
- **For Students**: Ask questions and get answers based on your course materials
- **For Educators**: Upload course documents (PDFs, Word docs) that students can query

### Real-World Example
Imagine you have a 100-page textbook on "Data Structures". Instead of reading the entire book to find information about "Binary Search Trees", you can ask:
- "What is a Binary Search Tree?"
- "How does BST insertion work?"

The chatbot will:
1. Search through the textbook
2. Find relevant sections
3. Use AI to generate a clear answer

---

## Key Concepts You Need to Know

### 1. Full-Stack Application
```
Frontend (What users see)  ←→  Backend (Business logic)  ←→  Database (Data storage)
   React/TypeScript              FastAPI/Python              SQLite/ChromaDB
```

### 2. REST API (How Frontend and Backend Talk)
- **API**: Application Programming Interface
- **REST**: Representational State Transfer
- **How it works**: Frontend sends HTTP requests, Backend sends JSON responses

Example:
```javascript
// Frontend makes a request
fetch('http://localhost:8000/api/v1/users/1')

// Backend responds with JSON
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com"
}
```

### 3. Database Types

#### a. Relational Database (SQLite)
Stores structured data in tables:
```
Users Table:
| id | username | email              | role    |
|----|----------|-------------------|---------|
| 1  | alice    | alice@email.com   | student |
| 2  | bob      | bob@email.com     | teacher |

Messages Table:
| id | user_id | content           | timestamp |
|----|---------|-------------------|-----------|
| 1  | 1       | "What is Python?" | 10:30 AM  |
```

#### b. Vector Database (ChromaDB)
Stores documents as mathematical vectors for semantic search:
```
Document: "Python is a programming language"
Vector: [0.2, 0.8, 0.1, 0.5, ...] (hundreds of numbers)

When you ask "What is Python?", your question is also converted to a vector,
and ChromaDB finds documents with similar vectors.
```

### 4. RAG (Retrieval-Augmented Generation)
```
Step 1: User asks "What is inheritance?"
Step 2: Search vector DB for relevant content
Step 3: Find: "Inheritance is when a class derives properties..."
Step 4: Send to LLM: "Based on this context: [...], answer: What is inheritance?"
Step 5: LLM generates a clear, contextualized answer
```

### 5. LLM (Large Language Model)
- **What**: AI models like Google's Gemini, OpenAI's GPT
- **Why**: They understand context and generate human-like responses
- **How**: You send text prompts, they return intelligent answers

---

## High-Level Architecture

### System Components
```
┌─────────────────────────────────────────────────────────────┐
│                    USER'S BROWSER                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │          Frontend (React Application)                 │  │
│  │  - Chat Interface                                     │  │
│  │  - Document Upload UI                                 │  │
│  │  - User Management                                    │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP Requests (REST API)
                     │ GET, POST, PUT, DELETE
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND SERVER                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         FastAPI Application (Python)                  │  │
│  │                                                        │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌──────────────┐ │  │
│  │  │   Users     │  │    Chat     │  │  Documents   │ │  │
│  │  │     API     │  │     API     │  │      API     │ │  │
│  │  └─────────────┘  └─────────────┘  └──────────────┘ │  │
│  │                                                        │  │
│  │  ┌──────────────────────────────────────────────────┐ │  │
│  │  │          Business Logic Layer                    │ │  │
│  │  │  - QA Service (Question Answering)              │ │  │
│  │  │  - Document Processing                           │ │  │
│  │  │  - User Management                               │ │  │
│  │  └──────────────────────────────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────┬───────────────────────┬────────────────────────┘
             │                       │
             ▼                       ▼
┌────────────────────────┐  ┌───────────────────────────┐
│   SQLite Database      │  │   ChromaDB (Vectors)      │
│                        │  │                           │
│  - Users table         │  │  - Document embeddings    │
│  - Messages table      │  │  - Semantic search        │
│  - Documents table     │  │                           │
└────────────────────────┘  └───────────────────────────┘
                     │
                     ▼
         ┌───────────────────────────┐
         │  Google Gemini LLM        │
         │  (External API)           │
         │                           │
         │  - Generates answers      │
         │  - Natural language       │
         └───────────────────────────┘
```

### Technology Stack

#### Frontend
- **React**: JavaScript library for building user interfaces
- **TypeScript**: Adds type safety to JavaScript
- **Tailwind CSS**: Utility-first CSS framework for styling
- **Axios**: HTTP client for API calls

#### Backend
- **FastAPI**: Modern, fast Python web framework
- **SQLAlchemy**: Database ORM (Object-Relational Mapping)
- **Pydantic**: Data validation using Python type hints
- **ChromaDB**: Vector database for semantic search
- **LangChain**: Framework for LLM applications

#### AI/ML
- **Google Gemini 2.5 Flash**: Large Language Model
- **Sentence Transformers**: Convert text to vector embeddings

---

## Backend Deep Dive

### Directory Structure
```
src/backend/
├── app/
│   ├── main.py              # Application entry point
│   ├── api/                 # API endpoints (routes)
│   │   ├── chat.py         # Chat endpoints
│   │   ├── documents.py    # Document management
│   │   └── users.py        # User management
│   ├── core/               # Core configuration
│   │   ├── config.py       # App settings
│   │   └── logging.py      # Logging setup
│   ├── db/                 # Database layer
│   │   ├── models.py       # SQLAlchemy models
│   │   └── session.py      # Database session
│   ├── schemas/            # Pydantic schemas
│   │   ├── user.py        # User data validation
│   │   ├── message.py     # Message data validation
│   │   └── document.py    # Document data validation
│   └── services/           # Business logic
│       └── qa_service.py  # Question answering logic
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
├── test.db                # SQLite database file
└── chroma_db/             # Vector database storage
```

### Let's Explore Each Backend Module

---

