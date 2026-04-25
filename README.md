# GLOVE Backend

Backend API for GLOVE's text-to-speech flow, built with FastAPI.

It currently exposes a small HTTP API that:

- accepts plain text
- generates English speech with `gTTS`
- returns an `.mp3` file to the caller
- removes the temporary audio file after the response is sent

## Tech Stack

- FastAPI
- Uvicorn
- Pydantic
- gTTS
- Docker

## Project Structure

```text
.
├── app
│   ├── api
│   │   └── v1
│   │       └── tts.py
│   ├── schemas
│   │   └── tts.py
│   ├── services
│   │   └── tts_service.py
│   └── main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Features

- `GET /health` health check endpoint
- `POST /api/v1/tts/generate` text-to-speech generation
- async service wrapper using `asyncio.to_thread(...)` so audio generation does not block the FastAPI event loop
- automatic cleanup of generated temporary files after download
- permissive CORS configuration for local integration and early development

## API Overview

### `GET /health`

Returns service status.

**Response**

```json
{
  "status": "healthy"
}
```

### `POST /api/v1/tts/generate`

Generates an MP3 file from input text.

**Request body**

```json
{
  "text": "Hello from GLOVE."
}
```

**Success response**

- content type: `audio/mpeg`
- file name: `speech.mp3`

**Validation / error behavior**

- returns `400` if `text` is empty or only whitespace
- returns `500` if speech generation fails

## Local Development

### 1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the API

```bash
uvicorn app.main:app --reload
```

The server will start at:

```text
http://127.0.0.1:8000
```

## Interactive Docs

Once the app is running, FastAPI provides:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Example Requests

### Health check

```bash
curl http://127.0.0.1:8000/health
```

### Generate speech

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/tts/generate" \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello from the GLOVE backend"}' \
  --output speech.mp3
```

## Docker

### Build the image

```bash
docker build -t glove-backend .
```

### Run the container

```bash
docker run -p 8000:8000 glove-backend
```

The container starts the app with:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Implementation Notes

- The TTS implementation currently uses `gTTS` with `lang='en'`, so generated speech is English by default.
- Audio is written to a temporary `.mp3` file before being streamed back.
- Cleanup is handled with a FastAPI background task after the response is sent.
- CORS is configured with `allow_origins=["*"]`; this is convenient for development but should be restricted in production.

## Current Limitations

- No authentication or rate limiting
- No persistent storage for generated files
- No configurable voice/language options through the API yet
- Errors are returned directly from the backend exception path, so production error handling may need tightening

## Production Considerations

Before deploying, it would be worth tightening a few things:

- restrict CORS to trusted frontend origins
- remove `--reload` from the container command
- add structured logging and monitoring
- add authentication if the endpoint should not be public
- add request size / rate controls

## Requirements

- Python 3.10+ recommended
- Internet connectivity for `gTTS` requests during audio generation

## License

Add the project's license here if one will be distributed with the repository.
