"""Utility functions for media processing and validation."""

import base64
import mimetypes
from typing import Optional, Tuple
from urllib.parse import urlparse

from .models import ContentItem, MediaType


def detect_mime_type(content_item: ContentItem) -> Optional[str]:
    """
    Detect MIME type from content item.
    
    Args:
        content_item: ContentItem to analyze
        
    Returns:
        Detected MIME type or None
    """
    # If MIME type is already provided, use it
    if content_item.mime_type:
        return content_item.mime_type
    
    # Try to detect from URL
    if content_item.url:
        parsed_url = urlparse(str(content_item.url))
        detected_type, _ = mimetypes.guess_type(parsed_url.path)
        if detected_type:
            return detected_type
    
    # Default MIME types based on media type
    default_mime_types = {
        MediaType.TEXT: "text/plain",
        MediaType.IMAGE: "image/png",
        MediaType.AUDIO: "audio/wav",
        MediaType.VIDEO: "video/mp4",
        MediaType.DOCUMENT: "application/octet-stream",
        MediaType.BINARY: "application/octet-stream"
    }
    
    return default_mime_types.get(content_item.type)


def validate_base64_content(content: str) -> Tuple[bool, Optional[bytes]]:
    """
    Validate and decode base64 content.
    
    Args:
        content: Base64 encoded string
        
    Returns:
        Tuple of (is_valid, decoded_bytes)
    """
    try:
        decoded = base64.b64decode(content, validate=True)
        return True, decoded
    except Exception:
        return False, None


def get_content_size(content_item: ContentItem) -> int:
    """
    Get size of content in bytes.
    
    Args:
        content_item: ContentItem to measure
        
    Returns:
        Size in bytes
    """
    if content_item.content:
        if content_item.type == MediaType.TEXT:
            return len(content_item.content.encode('utf-8'))
        else:
            # Base64 encoded content
            is_valid, decoded = validate_base64_content(content_item.content)
            if is_valid and decoded:
                return len(decoded)
            return len(content_item.content.encode('utf-8'))
    return 0


def create_text_content(text: str, mime_type: str = "text/plain") -> ContentItem:
    """Helper to create a text content item."""
    return ContentItem(
        type=MediaType.TEXT,
        content=text,
        mime_type=mime_type
    )


def create_image_content_from_url(url: str, mime_type: Optional[str] = None) -> ContentItem:
    """Helper to create an image content item from URL."""
    return ContentItem(
        type=MediaType.IMAGE,
        url=url,
        mime_type=mime_type or detect_mime_type(ContentItem(type=MediaType.IMAGE, url=url))
    )


def create_audio_content_from_url(url: str, mime_type: Optional[str] = None) -> ContentItem:
    """Helper to create an audio content item from URL."""
    return ContentItem(
        type=MediaType.AUDIO,
        url=url,
        mime_type=mime_type or detect_mime_type(ContentItem(type=MediaType.AUDIO, url=url))
    )


def create_image_content_from_base64(base64_content: str, mime_type: str = "image/png") -> ContentItem:
    """Helper to create an image content item from base64."""
    return ContentItem(
        type=MediaType.IMAGE,
        content=base64_content,
        mime_type=mime_type
    )


def create_audio_content_from_base64(base64_content: str, mime_type: str = "audio/wav") -> ContentItem:
    """Helper to create an audio content item from base64."""
    return ContentItem(
        type=MediaType.AUDIO,
        content=base64_content,
        mime_type=mime_type
    )
