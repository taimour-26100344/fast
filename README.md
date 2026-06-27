# Simple FastAPI App

A simple FastAPI application running on port 5000 with basic hello world and ping endpoints.

## Setup

1. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

You can start the server using Uvicorn directly or by running `main.py`:

```bash
python main.py
```

Or:

```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

## API Endpoints

- **Root / Hello World:** `GET http://localhost:5000/`
- **Ping:** `GET http://localhost:5000/ping`
- **API Documentation (Swagger UI):** `GET http://localhost:5000/docs`
