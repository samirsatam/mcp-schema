"""Pydantic models for MCP REST API request/response schemas."""

from enum import Enum
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field, HttpUrl, model_validator


class MediaType(str, Enum):
    """Supported media types for MCP requests."""
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    DOCUMENT = "document"
    BINARY = "binary"


class ContentItem(BaseModel):
    """Represents a single content item in a message."""
    type: MediaType = Field(..., description="Type of media content")
    content: Optional[str] = Field(None, description="Text content or base64-encoded media")
    url: Optional[HttpUrl] = Field(None, description="URL to external media resource")
    mime_type: Optional[str] = Field(None, description="MIME type of the content (e.g., image/png, audio/wav)")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional metadata for the content")
    
    @model_validator(mode='after')
    def validate_content_or_url(self):
        """Ensure either content or url is provided."""
        if not self.content and not self.url:
            raise ValueError("Either 'content' or 'url' must be provided")
        return self
    
    class Config:
        json_schema_extra = {
            "example": {
                "type": "text",
                "content": "What is the weather today?",
                "mime_type": "text/plain"
            }
        }


class MCPRequest(BaseModel):
    """Request model for MCP REST API."""
    message_id: Optional[str] = Field(None, description="Unique identifier for the request")
    contents: List[ContentItem] = Field(..., min_items=1, description="List of content items in the request")
    context: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional context for the request")
    user_id: Optional[str] = Field(None, description="Identifier for the end user")
    session_id: Optional[str] = Field(None, description="Session identifier for conversation tracking")
    parameters: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional parameters for MCP processing")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message_id": "msg-123",
                "contents": [
                    {
                        "type": "text",
                        "content": "Can you analyze this image?",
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
                "session_id": "session-789"
            }
        }


class MCPResponse(BaseModel):
    """Response model for MCP REST API."""
    message_id: Optional[str] = Field(None, description="Echo of request message_id")
    response_id: str = Field(..., description="Unique identifier for the response")
    contents: List[ContentItem] = Field(..., description="List of content items in the response")
    status: str = Field(..., description="Status of the response (success, error, partial)")
    error: Optional[str] = Field(None, description="Error message if status is error")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional metadata about the response")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message_id": "msg-123",
                "response_id": "resp-456",
                "status": "success",
                "contents": [
                    {
                        "type": "text",
                        "content": "The image shows a sunny day with clear skies.",
                        "mime_type": "text/plain"
                    }
                ],
                "metadata": {
                    "processing_time_ms": 150,
                    "model_version": "1.0"
                }
            }
        }


class ErrorResponse(BaseModel):
    """Error response model."""
    error: str = Field(..., description="Error message")
    error_code: Optional[str] = Field(None, description="Error code")
    details: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional error details")
    
    class Config:
        json_schema_extra = {
            "example": {
                "error": "Invalid request format",
                "error_code": "INVALID_REQUEST",
                "details": {
                    "field": "contents",
                    "reason": "At least one content item is required"
                }
            }
        }
