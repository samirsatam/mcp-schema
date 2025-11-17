"""MCP REST API Host package."""

__version__ = "1.0.0"

from .models import (
    MediaType,
    ContentItem,
    MCPRequest,
    MCPResponse,
    ErrorResponse,
)

__all__ = [
    "MediaType",
    "ContentItem",
    "MCPRequest",
    "MCPResponse",
    "ErrorResponse",
]
