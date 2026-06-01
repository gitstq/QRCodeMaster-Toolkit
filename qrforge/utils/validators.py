"""
Validators for QRForge
======================

Provides validation utilities for colors, URLs, and other inputs.
"""

import re
from typing import Tuple, Optional
from PIL import ImageColor


def validate_color(color: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a color string.
    
    Args:
        color: Color string (hex, name, or rgb)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check hex format
    if color.startswith('#'):
        if len(color) == 7 and all(c in '0123456789ABCDEFabcdef' for c in color[1:]):
            return True, None
        return False, "Invalid hex color format. Use #RRGGBB"
    
    # Check color name
    try:
        ImageColor.getrgb(color)
        return True, None
    except ValueError:
        return False, f"Invalid color name: {color}"


def validate_url(url: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a URL string.
    
    Args:
        url: URL to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    if url_pattern.match(url):
        return True, None
    return False, "Invalid URL format"


def validate_email(email: str) -> Tuple[bool, Optional[str]]:
    """
    Validate an email address.
    
    Args:
        email: Email address to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    if email_pattern.match(email):
        return True, None
    return False, "Invalid email format"


def validate_phone(phone: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a phone number.
    
    Args:
        phone: Phone number to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Remove common separators
    cleaned = re.sub(r'[\s\-\(\)\.]', '', phone)
    
    # Check if it's a valid phone number (digits only, with optional +)
    if re.match(r'^\+?\d{6,15}$', cleaned):
        return True, None
    return False, "Invalid phone number format"


def validate_wifi_ssid(ssid: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a WiFi SSID.
    
    Args:
        ssid: WiFi network name
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not ssid:
        return False, "SSID cannot be empty"
    if len(ssid) > 32:
        return False, "SSID cannot exceed 32 characters"
    return True, None
