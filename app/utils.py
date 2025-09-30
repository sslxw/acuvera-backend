# Utility functions for Acuvera backend
import logging
from typing import Optional

logger = logging.getLogger(__name__)

def validate_image_size(file_size: int, max_size_mb: int = 10) -> bool:
    """Validate that uploaded image is within size limits."""
    max_size_bytes = max_size_mb * 1024 * 1024
    return file_size <= max_size_bytes

def get_file_extension(filename: str) -> Optional[str]:
    """Extract file extension from filename."""
    if '.' in filename:
        return filename.rsplit('.', 1)[1].lower()
    return None

def is_valid_image_extension(extension: str) -> bool:
    """Check if file extension is a valid image format."""
    valid_extensions = {'jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp'}
    return extension in valid_extensions
