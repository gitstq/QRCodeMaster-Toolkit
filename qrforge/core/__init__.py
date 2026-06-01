"""Core modules for QRForge."""

from .generator import QRGenerator
from .beautifier import QRBeautifier

# Optional import for decoder
try:
    from .decoder import QRDecoder
    __all__ = ["QRGenerator", "QRDecoder", "QRBeautifier"]
except ImportError:
    __all__ = ["QRGenerator", "QRBeautifier"]
