"""
QRForge - Professional QR Code Generation and Decoding Tool
============================================================

A comprehensive QR code toolkit with beautification, batch processing,
and API capabilities.

Author: SOLO Agent
License: MIT
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "SOLO Agent"
__license__ = "MIT"

from .core.generator import QRGenerator
from .core.beautifier import QRBeautifier

# Optional import for decoder
try:
    from .core.decoder import QRDecoder
    __all__ = ["QRGenerator", "QRDecoder", "QRBeautifier"]
except ImportError:
    __all__ = ["QRGenerator", "QRBeautifier"]
