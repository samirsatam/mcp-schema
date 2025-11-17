"""Example client code demonstrating how to use the MCP REST API."""

import requests
import json
from typing import Dict, Any


def send_text_request(api_url: str, text: str, user_id: str = None) -> Dict[str, Any]:
    """Send a text-only request to the MCP API."""
    payload = {
        "message_id": "msg-text-001",
        "contents": [
            {
                "type": "text",
                "content": text,
                "mime_type": "text/plain"
            }
        ],
        "user_id": user_id or "user-123",
        "session_id": "session-001"
    }
    
    response = requests.post(f"{api_url}/mcp/process", json=payload)
    response.raise_for_status()
    return response.json()


def send_image_request(api_url: str, image_url: str, question: str = None, user_id: str = None) -> Dict[str, Any]:
    """Send a request with an image URL."""
    contents = []
    
    if question:
        contents.append({
            "type": "text",
            "content": question,
            "mime_type": "text/plain"
        })
    
    contents.append({
        "type": "image",
        "url": image_url,
        "mime_type": "image/png"
    })
    
    payload = {
        "message_id": "msg-image-001",
        "contents": contents,
        "user_id": user_id or "user-123",
        "session_id": "session-001"
    }
    
    response = requests.post(f"{api_url}/mcp/process", json=payload)
    response.raise_for_status()
    return response.json()


def send_audio_request(api_url: str, audio_url: str, user_id: str = None) -> Dict[str, Any]:
    """Send a request with an audio URL."""
    payload = {
        "message_id": "msg-audio-001",
        "contents": [
            {
                "type": "audio",
                "url": audio_url,
                "mime_type": "audio/wav"
            }
        ],
        "user_id": user_id or "user-123",
        "session_id": "session-001"
    }
    
    response = requests.post(f"{api_url}/mcp/process", json=payload)
    response.raise_for_status()
    return response.json()


def send_mixed_media_request(api_url: str, user_id: str = None) -> Dict[str, Any]:
    """Send a request with multiple media types."""
    payload = {
        "message_id": "msg-mixed-001",
        "contents": [
            {
                "type": "text",
                "content": "Please analyze these media files",
                "mime_type": "text/plain"
            },
            {
                "type": "image",
                "url": "https://example.com/image.jpg",
                "mime_type": "image/jpeg"
            },
            {
                "type": "audio",
                "url": "https://example.com/audio.mp3",
                "mime_type": "audio/mpeg"
            }
        ],
        "context": {
            "language": "en",
            "timezone": "UTC"
        },
        "user_id": user_id or "user-123",
        "session_id": "session-001",
        "parameters": {
            "priority": "normal"
        }
    }
    
    response = requests.post(f"{api_url}/mcp/process", json=payload)
    response.raise_for_status()
    return response.json()


def validate_request(api_url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate a request without processing it."""
    response = requests.post(f"{api_url}/mcp/validate", json=payload)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    # Example usage
    API_URL = "http://localhost:8000"
    
    print("Example 1: Text request")
    try:
        result = send_text_request(API_URL, "Hello, MCP!")
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}")
    
    print("\nExample 2: Image request")
    try:
        result = send_image_request(
            API_URL,
            "https://example.com/image.png",
            "What's in this image?"
        )
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}")
    
    print("\nExample 3: Validation")
    try:
        test_payload = {
            "contents": [
                {
                    "type": "text",
                    "content": "Test message"
                }
            ]
        }
        result = validate_request(API_URL, test_payload)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}")
