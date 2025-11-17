# MCP REST API Host

A REST API service for Model Context Protocol (MCP) host that supports multiple media types including text, images, audio, video, documents, and binary data. Built with FastAPI and following Pythonic conventions.

## Features

- **Multi-media Support**: Handle text, images, audio, video, documents, and binary content
- **Flexible Schema**: Generic JSON schema that accommodates various content types
- **Base64 & URL Support**: Accept content as base64-encoded strings or URLs
- **Request Validation**: Built-in validation for content types and formats
- **RESTful API**: Clean REST endpoints with proper error handling
- **OpenAPI Documentation**: Auto-generated API documentation at `/docs`

## Installation

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Service

Start the development server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### POST `/mcp/process`

Process an MCP request with multiple content types.

**Request Body:**
```json
{
  "message_id": "msg-123",
  "contents": [
    {
      "type": "text",
      "content": "What is the weather today?",
      "mime_type": "text/plain"
    },
    {
      "type": "image",
      "url": "https://example.com/image.png",
      "mime_type": "image/png"
    }
  ],
  "context": {
    "language": "en",
    "timezone": "UTC"
  },
  "user_id": "user-456",
  "session_id": "session-789",
  "parameters": {}
}
```

**Response:**
```json
{
  "message_id": "msg-123",
  "response_id": "resp-456",
  "status": "success",
  "contents": [
    {
      "type": "text",
      "content": "Processed text: What is the weather today?",
      "mime_type": "text/plain"
    }
  ],
  "metadata": {
    "content_items_processed": 2,
    "user_id": "user-456",
    "session_id": "session-789"
  }
}
```

### POST `/mcp/validate`

Validate an MCP request without processing it.

**Request Body:** Same as `/mcp/process`

**Response:**
```json
{
  "valid": true,
  "content_items": [
    {
      "index": 0,
      "type": "text",
      "valid": true,
      "errors": [],
      "content_size": 25
    }
  ],
  "total_items": 1
}
```

### GET `/health`

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Supported Media Types

The API supports the following media types:

- **text**: Plain text content
- **image**: Images (PNG, JPEG, GIF, etc.)
- **audio**: Audio files (WAV, MP3, etc.)
- **video**: Video files (MP4, AVI, etc.)
- **document**: Document files (PDF, DOCX, etc.)
- **binary**: Generic binary data

## Content Formats

### Text Content
```json
{
  "type": "text",
  "content": "Your text here",
  "mime_type": "text/plain"
}
```

### Image Content (URL)
```json
{
  "type": "image",
  "url": "https://example.com/image.png",
  "mime_type": "image/png"
}
```

### Image Content (Base64)
```json
{
  "type": "image",
  "content": "iVBORw0KGgoAAAANSUhEUgAA...",
  "mime_type": "image/png"
}
```

### Audio Content (URL)
```json
{
  "type": "audio",
  "url": "https://example.com/audio.wav",
  "mime_type": "audio/wav"
}
```

### Audio Content (Base64)
```json
{
  "type": "audio",
  "content": "UklGRiQAAABXQVZFZm10...",
  "mime_type": "audio/wav"
}
```

## Example Usage

### Python Example

```python
import requests

url = "http://localhost:8000/mcp/process"
payload = {
    "message_id": "msg-001",
    "contents": [
        {
            "type": "text",
            "content": "Analyze this image",
            "mime_type": "text/plain"
        },
        {
            "type": "image",
            "url": "https://example.com/image.jpg",
            "mime_type": "image/jpeg"
        }
    ],
    "user_id": "user-123",
    "session_id": "session-456"
}

response = requests.post(url, json=payload)
print(response.json())
```

### cURL Example

```bash
curl -X POST "http://localhost:8000/mcp/process" \
  -H "Content-Type: application/json" \
  -d '{
    "message_id": "msg-001",
    "contents": [
      {
        "type": "text",
        "content": "Hello, MCP!",
        "mime_type": "text/plain"
      }
    ],
    "user_id": "user-123"
  }'
```

## Project Structure

```
mcp-schema/
├── src/
│   ├── __init__.py   # Package initialization
│   ├── main.py       # FastAPI application and endpoints
│   ├── models.py     # Pydantic models for request/response
│   └── utils.py      # Utility functions for media processing
├── main.py           # Entry point for running the server
├── example_client.py # Example client code
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful request
- `400 Bad Request`: Invalid request format or validation errors
- `500 Internal Server Error`: Server-side errors

Error response format:
```json
{
  "error": "Error message",
  "error_code": "ERROR_CODE",
  "details": {
    "field": "contents",
    "reason": "At least one content item is required"
  }
}
```

## Development

### Code Style

This project follows Pythonic conventions:
- PEP 8 style guide
- Type hints for better code clarity
- Pydantic models for data validation
- Comprehensive docstrings

### Extending the API

To integrate with an actual MCP server:

1. Modify the `process_mcp_request()` function in `main.py`
2. Implement MCP protocol communication
3. Handle different media types according to your MCP server's capabilities

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
