# Academic Chatbot Backend

AI-Powered Academic Chatbot Backend built with FastAPI, integrating ChromaDB for vector storage and Google Gemini for answer generation.

## Features

- ✅ User management (CRUD operations)
- ✅ Document upload and processing (PDF, DOCX, TXT)
- ✅ Vector-based document storage with ChromaDB
- ✅ AI-powered Q&A with conversation context
- ✅ Chat history tracking
- ✅ Background task processing for document ingestion
- ✅ Comprehensive error handling and logging
- ✅ Full test coverage

## Quick Start

### 1. Installation

```bash
cd src/backend
pip install -r requirements.txt
```

### 2. Configuration

Create a `.env` file in the backend directory:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
DATABASE_URL=sqlite:///./test.db
CHROMA_PERSIST_DIRECTORY=./chroma_db
UPLOAD_DIR=./uploads
INGESTION_SCRIPT_PATH=../ingestion/text_processor/main.py
LOG_LEVEL=INFO
```

### 3. Run the Server

```bash
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

- API Documentation: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

### 4. Run Tests

```bash
pytest tests/test_api.py -v
```

All 11 tests should pass:
- ✅ Health check and root endpoint
- ✅ User CRUD operations
- ✅ Chat functionality
- ✅ Document upload and management
- ✅ File validation

## API Endpoints

### Health & Info
- `GET /` - Root endpoint with API info
- `GET /health` - Health check

### Users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/{user_id}` - Get user
- `GET /api/v1/users/` - List users
- `DELETE /api/v1/users/{user_id}` - Delete user

### Chat
- `POST /api/v1/chat/` - Send message and get AI response
- `GET /api/v1/chat/history/{user_id}` - Get chat history

### Documents
- `POST /api/v1/documents/upload` - Upload document
- `GET /api/v1/documents/status/{document_id}` - Check status
- `GET /api/v1/documents/list/{user_id}` - List documents
- `DELETE /api/v1/documents/{document_id}` - Delete document

## Example Usage

### 1. Create a User

```bash
curl -X POST http://localhost:8000/api/v1/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "student1", "email": "student1@example.com"}'
```

### 2. Upload a Document

```bash
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@path/to/document.pdf" \
  -F "user_id=1"
```

### 3. Ask a Question

```bash
curl -X POST http://localhost:8000/api/v1/chat/ \
  -H "Content-Type: application/json" \
  -d '{"message": "What is machine learning?", "user_id": 1}'
```

### 4. Get Chat History

```bash
curl http://localhost:8000/api/v1/chat/history/1
```

## Project Structure

```
src/backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       │   ├── chat.py          # Chat endpoints
│   │       │   ├── documents.py     # Document management
│   │       │   └── users.py         # User management
│   │       └── api.py               # API router
│   ├── core/
│   │   ├── config.py                # Configuration
│   │   └── logging.py               # Logging setup
│   ├── db/
│   │   ├── models/                  # Database models
│   │   │   ├── base.py
│   │   │   ├── conversation.py
│   │   │   ├── document.py
│   │   │   ├── message.py
│   │   │   └── user.py
│   │   └── session.py               # Database session
│   ├── schemas/                     # Pydantic schemas
│   │   ├── chat.py
│   │   ├── document.py
│   │   └── user.py
│   ├── services/                    # Business logic
│   │   ├── document_service.py
│   │   └── qa_service.py
│   ├── dependencies.py              # Dependency injection
│   └── main.py                      # FastAPI app
├── tests/
│   ├── conftest.py
│   └── test_api.py                  # Integration tests
├── .env                             # Environment variables
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Technology Stack

- **Framework**: FastAPI 0.128+
- **Database**: SQLite (PostgreSQL-ready)
- **ORM**: SQLAlchemy 2.0+
- **Vector Store**: ChromaDB
- **Embeddings**: HuggingFace (all-MiniLM-L6-v2)
- **LLM**: Google Gemini Pro
- **Testing**: pytest, httpx

## Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| `GOOGLE_API_KEY` | Required | Google Gemini API key |
| `DATABASE_URL` | `sqlite:///./test.db` | Database connection string |
| `CHROMA_PERSIST_DIRECTORY` | `./chroma_db` | ChromaDB storage path |
| `UPLOAD_DIR` | `./uploads` | File upload directory |
| `MAX_FILE_SIZE` | `104857600` | Max file size (100MB) |
| `ALLOWED_EXTENSIONS` | `[.pdf, .docx, .txt, .doc]` | Allowed file types |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Embedding model name |
| `LLM_MODEL` | `gemini-pro` | LLM model name |
| `LLM_TEMPERATURE` | `0.7` | LLM temperature |
| `LOG_LEVEL` | `INFO` | Logging level |

## Development

### Adding New Endpoints

1. Create endpoint in `app/api/v1/endpoints/`
2. Add router to `app/api/v1/api.py`
3. Create schemas in `app/schemas/`
4. Add tests in `tests/`

### Database Migrations

For production, use Alembic:

```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in the uvicorn command
2. **Database locked**: Stop all running instances
3. **ChromaDB errors**: Delete `./chroma_db` and restart
4. **Import errors**: Make sure you're in the backend directory

### Logs

Check `app.log` for detailed error messages and debugging information.

## Production Deployment

Before deploying to production:

1. Change `DATABASE_URL` to PostgreSQL
2. Set up proper environment variable management
3. Configure CORS allowed origins
4. Add authentication/authorization
5. Set up SSL/TLS
6. Configure rate limiting
7. Set up monitoring and alerting
8. Use production WSGI server (e.g., Gunicorn)

## License

MIT

## Support

For issues and questions, please create an issue in the GitHub repository.
