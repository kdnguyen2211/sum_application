# Sum Calculator Application

A simple web-based sum calculator application built with FastAPI (Python backend) and HTML/CSS/JavaScript frontend.

## Project Structure

```
sum_application/
├── pyproject.toml          # Project configuration for uv
├── src/
│   ├── backend/
│   │   └── main.py         # FastAPI application
│   └── frontend/
│       └── index.html      # Web interface
└── README.md               # This file
```

## Requirements

- Python 3.9 or higher
- `uv` package manager

## Installation

1. **Install uv** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Install project dependencies**:
   ```bash
   cd d:\code\sum_application
   uv sync
   ```

## Running the Application

### Option 1: Using Python directly (Recommended)

```bash
cd d:\code\sum_application
python src/backend/main.py
```

### Option 2: Using uvicorn with reload mode (for development)

```bash
python -m uvicorn src.backend.main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 3: Using uv directly

```bash
uv run -m uvicorn src.backend.main:app --host 0.0.0.0 --port 8000 --reload
```

## Accessing the Application

### From the same machine:
```
http://localhost:8000
```

### From another machine on the network:
Replace `YOUR_COMPUTER_IP` with your computer's IP address:
```
http://YOUR_COMPUTER_IP:8000
```

**To find your computer's IP address:**
- On Windows: Open PowerShell and run `ipconfig` - look for "IPv4 Address" (usually something like 192.168.x.x or 10.x.x.x)

### Example:
If your computer's IP is `192.168.1.100`, access from another device:
```
http://192.168.1.100:8000
```

## Features

### Backend (`src/backend/main.py`)
- **FastAPI** REST API server
- `/api/sum` - POST endpoint that accepts a list of integers and returns their sum
- `/health` - Health check endpoint
- Static file serving for the frontend

### Frontend (`src/frontend/index.html`)
- Modern, responsive UI with gradient background
- Add integers to a list
- Real-time sum calculation via API calls
- Remove individual numbers from the list
- Clear all numbers at once
- Visual feedback with notifications
- Mobile-friendly design

## API Endpoints

### POST /api/sum
**Request:**
```json
{
  "numbers": [1, 2, 3, 4, 5]
}
```

**Response:**
```json
{
  "numbers": [1, 2, 3, 4, 5],
  "result": 15
}
```

### GET /health
Returns the health status of the server.

**Response:**
```json
{
  "status": "ok"
}
```

## Development

- The application runs on `http://127.0.0.1:8000` (localhost)
- Use the `--reload` flag in uvicorn to auto-reload on code changes
- All dependencies are specified in `pyproject.toml`

## Dependencies

- **FastAPI** - Modern web framework for building APIs
- **Uvicorn** - ASGI server implementation

## License

Free to use for educational purposes.
