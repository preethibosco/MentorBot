# Getting Started with Academic Chatbot

This guide will help you set up, run, debug, and troubleshoot the Academic Chatbot application.

## Table of Contents
- [Project Overview](#project-overview)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Initial Setup](#initial-setup)
- [Running the Application](#running-the-application)
- [Debugging](#debugging)
- [Log Files](#log-files)
- [Common Commands](#common-commands)
- [Troubleshooting](#troubleshooting)
- [Testing](#testing)

---

## Project Overview

The Academic Chatbot is a full-stack application that helps students and educators interact with educational materials using AI. It consists of:
- **Backend**: FastAPI-based REST API with SQLAlchemy ORM
- **Frontend**: React TypeScript application with Tailwind CSS
- **Ingestion Service**: Document processing and embedding service
- **Vector Database**: ChromaDB for document storage and retrieval
- **LLM**: Google Gemini 2.5 Flash for question answering

---

## Prerequisites

### Required Software

#### For Local Development
- **Python**: 3.11 or higher
- **Node.js**: 16.x or higher
- **npm**: 8.x or higher
- **Git**: For version control

#### For Docker Deployment (Alternative)
- **Docker**: 20.x or higher
- **Docker Compose**: 2.x or higher

### API Keys
- **Google API Key**: Required for Gemini LLM access
  - Get your key from: https://makersuite.google.com/app/apikey

---

## Project Structure

```
ChatBot/
├── frontend/                # React frontend application
│   ├── src/
│   │   ├── components/      # React components (ChatInterface, DocumentUpload, etc.)
│   │   ├── pages/           # Page components (StudentPage, EducatorPage)
│   │   ├── services/        # API services
│   │   ├── types/           # TypeScript type definitions
│   │   └── utils/           # Utility functions
│   ├── public/              # Static assets
│   ├── .env                 # Frontend environment variables
│   ├── package.json         # Node dependencies
│   └── node_modules/        # Node packages (generated)
├── src/
│   ├── backend/             # FastAPI backend service
│   │   ├── app/
│   │   │   ├── api/         # API endpoints (users, chat, documents)
│   │   │   ├── core/        # Configuration and logging
│   │   │   ├── db/          # Database models and session
│   │   │   ├── schemas/     # Pydantic schemas
│   │   │   └── services/    # Business logic (QA service)
│   │   ├── venv/            # Python virtual environment
│   │   ├── .env             # Environment variables
│   │   ├── requirements.txt # Python dependencies
│   │   ├── test.db          # SQLite database
│   │   ├── app.log          # Application log file
│   │   ├── chroma_db/       # ChromaDB vector store
│   │   └── uploads/         # Uploaded documents
│   └── ingestion/           # Document processing service
│       ├── text_processor/  # Text processing logic
│       ├── venv/            # Python virtual environment
│       └── tests/           # Ingestion tests
├── GETTING_STARTED.md       # This file
├── README.md                # Project overview
├── Architecture.md          # System architecture
└── docker-compose.yml       # Docker configuration
```

---

## Initial Setup

### 1. Clone the Repository
```bash
cd /home/preethi/Work/MICH/ChatBot
```

### 2. Backend Setup

#### a. Create Python Virtual Environment
```bash
cd src/backend
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# venv\Scripts\activate   # On Windows
```

#### b. Install Dependencies
```bash
pip install -r requirements.txt
```

#### c. Configure Environment Variables
Create or edit the `.env` file in `src/backend/`:
```bash
nano .env
```

Add the following variables:
```env
GOOGLE_API_KEY=your_google_api_key_here
DATABASE_URL=sqlite:///./test.db
CHROMA_PERSIST_DIRECTORY=./chroma_db
UPLOAD_DIR=./uploads
INGESTION_SCRIPT_PATH=../ingestion/text_processor/main.py
LOG_LEVEL=INFO
```

**Important**: Replace `your_google_api_key_here` with your actual Google API key.

#### d. Initialize Database
The database will be created automatically on first run.

### 3. Frontend Setup

#### a. Navigate to Frontend Directory
```bash
cd /home/preethi/Work/MICH/ChatBot/frontend
```

#### b. Install Dependencies
```bash
npm install
```

#### c. Configure Environment Variables
Create or edit the `.env` file in `frontend/`:
```bash
nano .env
```

Add:
```env
REACT_APP_API_URL=http://localhost:8000/api/v1
```

### 4. Ingestion Service Setup (Optional)

```bash
cd /home/preethi/Work/MICH/ChatBot/src/ingestion
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # If requirements.txt exists
```

---

## Running the Application

### Method 1: Run Backend and Frontend Separately (Recommended for Development)

#### Terminal 1 - Start Backend
```bash
cd /home/preethi/Work/MICH/ChatBot/src/backend
source venv/bin/activate
uvicorn app.main:app --reload
```

The backend will start on: **http://localhost:8000**
- API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

#### Terminal 2 - Start Frontend
```bash
cd /home/preethi/Work/MICH/ChatBot/frontend
npm start
```

The frontend will start on: **http://localhost:3000**
(If port 3000 is busy, use: `PORT=3002 npm start`)

### Method 2: Run with Auto-Reload (Development)

Both services above already include auto-reload:
- Backend: `--reload` flag automatically restarts on code changes
- Frontend: React dev server automatically reloads on changes

### Method 3: Using Docker (Production)

#### Build and Start with Docker
```bash
cd /home/preethi/Work/MICH/ChatBot
docker compose build
docker compose up -d
```

#### Access the Application
- **Frontend**: http://localhost:3002
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

#### Check Container Status
```bash
docker ps --filter "name=chatbot"
```

#### View Container Logs
```bash
# Backend logs
docker logs chatbot-backend-1

# Frontend logs
docker logs chatbot-frontend-1

# Follow logs in real-time
docker logs -f chatbot-backend-1
docker logs -f chatbot-frontend-1
```

#### Stop the Application
```bash
cd /home/preethi/Work/MICH/ChatBot
docker compose down
```

#### Restart Containers
```bash
docker compose restart
```

#### Rebuild After Code Changes
```bash
docker compose down
docker compose build
docker compose up -d
```

---

## Debugging

### Backend Debugging

#### 1. Enable Debug Logging
Edit `src/backend/.env`:
```env
LOG_LEVEL=DEBUG
```

#### 2. Run Backend with Debugger
```bash
cd src/backend
source venv/bin/activate
python -m debugpy --listen 5678 --wait-for-client -m uvicorn app.main:app --reload
```

#### 3. View Real-Time Logs
```bash
# Follow the application log
tail -f /home/preethi/Work/MICH/ChatBot/src/backend/app.log

# Follow uvicorn server output (in separate terminal while server is running)
# The output is shown in the terminal where you started the server
```

#### 4. Interactive API Testing
Visit http://localhost:8000/docs for Swagger UI where you can:
- View all endpoints
- Test endpoints directly
- See request/response schemas
- View example responses

### Frontend Debugging

#### 1. Browser Developer Tools
- Open browser DevTools (F12)
- Check Console tab for errors
- Check Network tab for API call issues

#### 2. Enable Source Maps
Source maps are enabled by default in development mode.

#### 3. React DevTools
Install React Developer Tools browser extension for component inspection.

### Database Debugging

#### View Database Contents
```bash
cd /home/preethi/Work/MICH/ChatBot/src/backend
sqlite3 test.db

# Inside sqlite3 prompt:
.tables                    # List all tables
.schema users             # View users table schema
SELECT * FROM users;      # View all users
SELECT * FROM messages;   # View all messages
.quit                     # Exit sqlite3
```

---

## Log Files

### Backend Logs

#### Application Log
**Location**: `/home/preethi/Work/MICH/ChatBot/src/backend/app.log`

**View latest logs**:
```bash
tail -f /home/preethi/Work/MICH/ChatBot/src/backend/app.log
```

**View last 100 lines**:
```bash
tail -100 /home/preethi/Work/MICH/ChatBot/src/backend/app.log
```

**Search for errors**:
```bash
grep -i "error" /home/preethi/Work/MICH/ChatBot/src/backend/app.log
```

**Search for specific user activity**:
```bash
grep "user.*1" /home/preethi/Work/MICH/ChatBot/src/backend/app.log
```

**View logs from specific time**:
```bash
grep "2026-01-05 08:" /home/preethi/Work/MICH/ChatBot/src/backend/app.log
```

#### Server Output
The uvicorn server outputs logs directly to the terminal where it's running.

**Check running background processes**:
```bash
# Find backend process
ps aux | grep uvicorn

# Find frontend process
ps aux | grep "react-scripts"
```

### Frontend Logs

Frontend logs appear in:
1. **Browser Console**: F12 → Console tab
2. **Terminal**: Where `npm start` is running
3. **Network Tab**: F12 → Network tab for API calls

---

## Common Commands

### Backend Commands

```bash
# Activate virtual environment
cd /home/preethi/Work/MICH/ChatBot/src/backend
source venv/bin/activate

# Start backend server
uvicorn app.main:app --reload

# Start on different port
uvicorn app.main:app --reload --port 8001

# Run tests
pytest

# Run specific test file
pytest tests/test_chat.py

# Run with coverage
pytest --cov=app

# Install new dependency
pip install package_name
pip freeze > requirements.txt

# Check database
sqlite3 test.db

# Clear ChromaDB (vector database)
rm -rf chroma_db/

# View logs
tail -f app.log

# Stop backend (if running in background)
pkill -f uvicorn
```

### Frontend Commands

```bash
# Navigate to frontend
cd /home/preethi/Work/MICH/ChatBot/frontend

# Install dependencies
npm install

# Start development server
npm start

# Start on specific port
PORT=3002 npm start

# Build for production
npm run build

# Run tests
npm test

# Install new dependency
npm install package-name

# Remove node_modules and reinstall
rm -rf node_modules
npm install

# Clear npm cache
npm cache clean --force

# Stop frontend (if running in background)
pkill -f "react-scripts"
```

### Database Commands

```bash
# Access database
cd /home/preethi/Work/MICH/ChatBot/src/backend
sqlite3 test.db

# Backup database
cp test.db test.db.backup

# Reset database (delete all data)
rm test.db
# Database will be recreated on next backend startup

# View table structure
sqlite3 test.db ".schema"

# Export data
sqlite3 test.db ".dump" > database_backup.sql

# Import data
sqlite3 test.db < database_backup.sql
```

### Docker Commands

```bash
# Navigate to project root
cd /home/preethi/Work/MICH/ChatBot

# Build Docker images
docker compose build

# Start containers in detached mode
docker compose up -d

# Stop containers
docker compose down

# Restart containers
docker compose restart

# View running containers
docker ps --filter "name=chatbot"

# View all containers (including stopped)
docker ps -a --filter "name=chatbot"

# View backend logs
docker logs chatbot-backend-1

# View frontend logs
docker logs chatbot-frontend-1

# Follow logs in real-time
docker logs -f chatbot-backend-1
docker logs -f chatbot-frontend-1

# Access container shell
docker exec -it chatbot-backend-1 bash
docker exec -it chatbot-frontend-1 sh

# Remove containers and volumes
docker compose down -v

# Rebuild and restart
docker compose down
docker compose build
docker compose up -d
```

### Process Management

```bash
# Check what's running on a port
lsof -i :8000  # Backend port
lsof -i :3000  # Frontend port
lsof -i :3002  # Docker frontend port

# Kill process on specific port
lsof -ti:8000 | xargs kill -9
lsof -ti:3000 | xargs kill -9
lsof -ti:3002 | xargs kill -9

# View all running processes
ps aux | grep -E "uvicorn|react-scripts"

# View Docker processes
docker ps
```

---

## Troubleshooting

### Backend Issues

#### Issue: Port 8000 already in use
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn app.main:app --reload --port 8001
```

#### Issue: Module not found
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: Database locked
```bash
# Stop all backend instances
pkill -f uvicorn

# Restart backend
uvicorn app.main:app --reload
```

#### Issue: Google API Key error
```bash
# Check .env file
cat .env | grep GOOGLE_API_KEY

# Ensure key is set correctly (no quotes, no spaces)
GOOGLE_API_KEY=your_key_here
```

#### Issue: Model not found (gemini-pro, gemini-1.5-flash)
The model name has been updated to `gemini-2.5-flash`. This should be automatically configured. If you see this error:
```bash
# Check current model in config
grep LLM_MODEL /home/preethi/Work/MICH/ChatBot/src/backend/app/core/config.py

# Should show: LLM_MODEL: str = "gemini-2.5-flash"
```

#### Issue: Pydantic deprecation warnings
These are non-critical warnings. The code has been updated to use `from_attributes = True` instead of deprecated `orm_mode = True`.

### Frontend Issues

#### Issue: Port 3000 already in use
```bash
# Use a different port
PORT=3002 npm start

# Or kill the process on port 3000
lsof -ti:3000 | xargs kill -9
```

#### Issue: Cannot connect to backend
1. Verify backend is running: `curl http://localhost:8000/health`
2. Check `.env` file has correct API URL:
   ```env
   REACT_APP_API_URL=http://localhost:8000/api/v1
   ```
3. Restart frontend after changing `.env`

#### Issue: Blank page or crash
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

#### Issue: Module not found
```bash
# Install dependencies
npm install

# If specific module is missing
npm install missing-module-name
```

### API Connection Issues

#### Issue: CORS errors
The backend is configured to allow all origins in development. If you still see CORS errors:
1. Check backend logs for errors
2. Verify backend is running on correct port
3. Check frontend `.env` has correct backend URL

#### Issue: 404 Not Found
1. Check the endpoint exists: http://localhost:8000/docs
2. Verify API version in URL: `/api/v1/...`
3. Check backend logs for routing errors

#### Issue: 500 Internal Server Error
1. Check backend logs: `tail -f app.log`
2. Look for error details in response
3. Verify database and ChromaDB are accessible

### Document Upload Issues

#### Issue: Upload fails
1. Check `uploads/` directory exists and is writable
2. Verify file size is under 100MB
3. Check file extension is allowed (.pdf, .docx, .txt, .doc)
4. Check backend logs for detailed error

#### Issue: Documents not searchable
1. Verify ChromaDB directory exists: `ls chroma_db/`
2. Check ingestion service is working
3. Review logs for embedding errors

### Docker Issues

#### Issue: Port already in use
```bash
# Find what's using the port
docker ps -a

# If another container is using the port, stop it
docker stop container_name

# Or modify docker-compose.yml to use different port
# Change "3002:3000" to "3003:3000" for frontend
```

#### Issue: Container won't start
```bash
# Check container logs
docker logs chatbot-backend-1
docker logs chatbot-frontend-1

# Check container status
docker ps -a --filter "name=chatbot"

# Remove and recreate containers
docker compose down
docker compose up -d
```

#### Issue: Changes not reflected in container
```bash
# Rebuild the image
docker compose down
docker compose build --no-cache
docker compose up -d
```

#### Issue: Out of disk space
```bash
# Remove unused Docker resources
docker system prune -a

# Remove specific volumes
docker compose down -v
```

#### Issue: Environment variables not working
```bash
# Check if .env file exists
ls -la src/backend/.env

# Rebuild after changing .env
docker compose down
docker compose build
docker compose up -d
```

#### Issue: Cannot connect to backend from frontend container
1. Check both containers are running: `docker ps`
2. Verify backend health: `curl http://localhost:8000/health`
3. Check network: `docker network ls`
4. Review docker-compose.yml for network configuration

---

## Testing

### Backend Tests

```bash
cd /home/preethi/Work/MICH/ChatBot/src/backend
source venv/bin/activate

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_api.py

# Run with coverage report
pytest --cov=app --cov-report=html

# View coverage report
open htmlcov/index.html  # On Mac
xdg-open htmlcov/index.html  # On Linux
```

### Frontend Tests

```bash
cd /home/preethi/Work/MICH/ChatBot/frontend

# Run tests
npm test

# Run tests with coverage
npm test -- --coverage

# Run tests in watch mode
npm test -- --watch
```

### Manual Testing

#### Test User Creation
1. Open http://localhost:3002
2. Click "Create New Account"
3. Enter username and email
4. Verify user is created

#### Test Document Upload
1. Login as a user
2. Switch to "Educator View"
3. Click "Upload Document"
4. Select a PDF or DOCX file
5. Verify upload completes

#### Test Chat Functionality
1. Ensure documents are uploaded
2. Switch to "Student View"
3. Type a question related to uploaded content
4. Verify AI responds appropriately

#### Test Clear Chat
1. Send several messages
2. Click "Clear Chat" button in header
3. Confirm deletion
4. Verify chat history is cleared

---

## Environment Variables Reference

### Backend (.env)
```env
# Required
GOOGLE_API_KEY=your_google_api_key

# Database
DATABASE_URL=sqlite:///./test.db

# Storage
CHROMA_PERSIST_DIRECTORY=./chroma_db
UPLOAD_DIR=./uploads

# Services
INGESTION_SCRIPT_PATH=../ingestion/text_processor/main.py

# Logging
LOG_LEVEL=INFO  # Options: DEBUG, INFO, WARNING, ERROR
```

### Frontend (.env)
```env
# Backend API URL
REACT_APP_API_URL=http://localhost:8000/api/v1
```

---

## Quick Start Checklist

- [ ] Python 3.11+ installed
- [ ] Node.js 16+ installed
- [ ] Google API key obtained
- [ ] Backend virtual environment created
- [ ] Backend dependencies installed
- [ ] Backend `.env` configured with API key
- [ ] Frontend dependencies installed
- [ ] Frontend `.env` configured with backend URL
- [ ] Backend started successfully (http://localhost:8000)
- [ ] Frontend started successfully (http://localhost:3000 or 3002)
- [ ] Can access API docs (http://localhost:8000/docs)
- [ ] Can create user account
- [ ] Can upload document
- [ ] Can ask questions and get responses

---

## Support and Additional Resources

- **API Documentation**: http://localhost:8000/docs (when backend is running)
- **Project README**: `/home/preethi/Work/MICH/ChatBot/README.md`
- **Architecture**: `/home/preethi/Work/MICH/ChatBot/Architecture.md`
- **Testing Guide**: `/home/preethi/Work/MICH/ChatBot/TESTING_GUIDE.md`

---

## Tips for Development

1. **Always activate virtual environments** before running Python commands
2. **Check logs first** when debugging issues
3. **Use `--reload` flag** during development for auto-restart
4. **Clear browser cache** if frontend behaves unexpectedly
5. **Restart both services** after changing environment variables
6. **Keep terminals organized** - one for backend, one for frontend
7. **Use API docs** (http://localhost:8000/docs) for testing endpoints
8. **Monitor logs in real-time** with `tail -f app.log`
9. **Backup database** before making schema changes
10. **Test in browser incognito mode** to avoid cache issues

---

Last Updated: 2026-01-05
