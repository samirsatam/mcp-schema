"""FastAPI application for MCP REST API host."""

import base64
import hashlib
import logging
import uuid
from typing import Dict, Any

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .models import MCPRequest, MCPResponse, ErrorResponse, MediaType, ContentItem

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="MCP REST API Host",
    description="REST API for Model Context Protocol host supporting multiple media types",
    version="1.0.0"
)

# Add CORS middleware for cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def validate_media_content(content_item: ContentItem) -> Dict[str, Any]:
    """
    Validate and process media content.
    
    Args:
        content_item: ContentItem to validate
        
    Returns:
        Dict with validation results and processed content info
    """
    validation_result = {
        "valid": True,
        "content_size": 0,
        "content_type": content_item.mime_type,
        "errors": []
    }
    
    # Check if content or url is provided
    if not content_item.content and not content_item.url:
        validation_result["valid"] = False
        validation_result["errors"].append("Either 'content' or 'url' must be provided")
        return validation_result
    
    # Validate content based on type
    if content_item.type == MediaType.TEXT:
        if content_item.content:
            validation_result["content_size"] = len(content_item.content.encode('utf-8'))
        if not content_item.mime_type:
            content_item.mime_type = "text/plain"
    
    elif content_item.type in [MediaType.IMAGE, MediaType.AUDIO, MediaType.VIDEO, MediaType.BINARY]:
        if content_item.content:
            # Validate base64 encoding
            try:
                decoded = base64.b64decode(content_item.content)
                validation_result["content_size"] = len(decoded)
            except Exception as e:
                validation_result["valid"] = False
                validation_result["errors"].append(f"Invalid base64 encoding: {str(e)}")
        
        # Validate MIME type is provided for media
        if not content_item.mime_type:
            validation_result["errors"].append(
                f"MIME type should be provided for {content_item.type} content"
            )
    
    elif content_item.type == MediaType.DOCUMENT:
        if not content_item.mime_type:
            content_item.mime_type = "application/octet-stream"
    
    return validation_result


def process_mcp_request(request: MCPRequest) -> MCPResponse:
    """
    Process MCP request and generate response.
    
    This is a placeholder implementation. In a real scenario, this would:
    - Connect to MCP server
    - Process the request through MCP protocol
    - Handle various media types appropriately
    - Return structured response
    
    Args:
        request: MCPRequest object
        
    Returns:
        MCPResponse object
    """
    # Validate all content items
    validation_errors = []
    for idx, content_item in enumerate(request.contents):
        validation = validate_media_content(content_item)
        if not validation["valid"]:
            validation_errors.extend([
                f"Content item {idx}: {error}" for error in validation["errors"]
            ])
    
    if validation_errors:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "Content validation failed",
                "errors": validation_errors
            }
        )
    
    # Generate response ID
    response_id = str(uuid.uuid4())
    
    # Process request based on content types
    response_contents = []
    
    for content_item in request.contents:
        # This is where you would integrate with actual MCP protocol
        # For now, we'll create a placeholder response
        
        if content_item.type == MediaType.TEXT:
            # Process text content
            response_contents.append(ContentItem(
                type=MediaType.TEXT,
                content=f"Processed text: {content_item.content}",
                mime_type="text/plain"
            ))
        
        elif content_item.type == MediaType.IMAGE:
            # Process image content
            response_contents.append(ContentItem(
                type=MediaType.TEXT,
                content="Image processed successfully. [This would contain actual MCP processing result]",
                mime_type="text/plain"
            ))
        
        elif content_item.type == MediaType.AUDIO:
            # Process audio content
            response_contents.append(ContentItem(
                type=MediaType.TEXT,
                content="Audio processed successfully. [This would contain actual MCP processing result]",
                mime_type="text/plain"
            ))
        
        else:
            # Handle other media types
            response_contents.append(ContentItem(
                type=MediaType.TEXT,
                content=f"{content_item.type} content processed successfully.",
                mime_type="text/plain"
            ))
    
    return MCPResponse(
        message_id=request.message_id,
        response_id=response_id,
        contents=response_contents,
        status="success",
        metadata={
            "content_items_processed": len(request.contents),
            "user_id": request.user_id,
            "session_id": request.session_id
        }
    )


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint for health check."""
    return {
        "service": "MCP REST API Host",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/mcp/process", response_model=MCPResponse, tags=["MCP"])
async def process_mcp(request: MCPRequest):
    """
    Process MCP request with support for multiple media types.
    
    This endpoint accepts a JSON request containing:
    - Multiple content items (text, images, audio, video, documents, binary)
    - Context information
    - User and session identifiers
    - Additional parameters
    
    Returns a structured response with processed content.
    """
    try:
        logger.info(f"Processing MCP request: message_id={request.message_id}, "
                   f"user_id={request.user_id}, contents={len(request.contents)}")
        
        response = process_mcp_request(request)
        
        logger.info(f"Successfully processed request: response_id={response.response_id}")
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing MCP request: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "Internal server error",
                "error_code": "INTERNAL_ERROR",
                "details": {"message": str(e)}
            }
        )


@app.post("/mcp/validate", tags=["MCP"])
async def validate_request(request: MCPRequest):
    """
    Validate MCP request without processing.
    
    Useful for client-side validation and testing.
    """
    validation_results = []
    
    for idx, content_item in enumerate(request.contents):
        validation = validate_media_content(content_item)
        validation_results.append({
            "index": idx,
            "type": content_item.type,
            "valid": validation["valid"],
            "errors": validation["errors"],
            "content_size": validation["content_size"]
        })
    
    all_valid = all(result["valid"] for result in validation_results)
    
    return {
        "valid": all_valid,
        "content_items": validation_results,
        "total_items": len(request.contents)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
