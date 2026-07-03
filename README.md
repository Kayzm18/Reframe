# Reframe 🎬

A full-stack video processing pipeline application with a Python FastAPI backend and React frontend.

## Project Structure

```
reframe/
├── backend/              # Python FastAPI backend
│   ├── pipeline/        # Video processing modules
│   │   ├── __init__.py
│   │   └── processor.py
│   ├── main.py          # FastAPI application
│   └── requirements.txt # Python dependencies
├── frontend/            # React frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   └── package.json     # Node dependencies
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## Backend Setup

### 1. Navigate to the backend directory

```bash
cd backend
```

### 2. Create a virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the backend server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

### API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check endpoint
- `GET /api/v1/pipeline/status` - Pipeline status

### API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Frontend Setup

### 1. Navigate to the frontend directory

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Run the development server

```bash
npm start
```

The application will open at `http://localhost:3000`

## Running the Full Stack

### Two Terminals Required

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

## Development

### Backend Development

The backend uses FastAPI with hot-reload enabled. Any changes to Python files will automatically restart the server.

### Frontend Development

The frontend uses Create React App with hot-reload. Changes to React components will automatically refresh the browser.

### Pipeline Module

The `pipeline` module contains video processing functionality:

- `VideoProcessor` class for handling video operations
- Frame extraction
- Video metadata retrieval
- Context manager support for resource cleanup

Example usage:

```python
from pipeline import VideoProcessor

with VideoProcessor() as processor:
    processor.load_video("path/to/video.mp4")
    metadata = processor.get_metadata()
    frames = processor.extract_frames(interval=30)
```

## Building for Production

### Backend

The backend can be deployed using Docker, Gunicorn with Uvicorn workers, or cloud platforms.

### Frontend

```bash
cd frontend
npm run build
```

This creates an optimized production build in the `build/` directory.

## Technologies Used

### Backend
- FastAPI - Modern Python web framework
- Uvicorn - ASGI server
- OpenCV - Video processing
- NumPy - Numerical operations
- Pydantic - Data validation

### Frontend
- React 18 - UI library
- Axios - HTTP client
- Create React App - Build tooling

## License

MIT