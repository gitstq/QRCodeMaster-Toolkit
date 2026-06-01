"""
Tests for QRForge Beautifier Module
===================================
"""

import pytest
from pathlib import Path
import tempfile
from PIL import Image

from qrforge.core.generator import QRGenerator
from qrforge.core.beautifier import QRBeautifier


class TestQRBeautifier:
    """Test cases for QRBeautifier class."""
    
    @pytest.fixture
    def sample_qr_image(self):
        """Create a sample QR code image for testing."""
        generator = QRGenerator()
        return generator.generate("https://example.com")
    
    def test_apply_gradient(self, sample_qr_image):
        """Test gradient color application."""
        beautifier = QRBeautifier()
        result = beautifier.apply_gradient(
            sample_qr_image,
            "#FF0000",
            "#0000FF"
        )
        
        assert result is not None
        assert isinstance(result, Image.Image)
    
    def test_apply_gradient_vertical(self, sample_qr_image):
        """Test vertical gradient application."""
        beautifier = QRBeautifier()
        result = beautifier.apply_gradient(
            sample_qr_image,
            "#FF0000",
            "#0000FF",
            direction='vertical'
        )
        
        assert result is not None
    
    def test_apply_gradient_diagonal(self, sample_qr_image):
        """Test diagonal gradient application."""
        beautifier = QRBeautifier()
        result = beautifier.apply_gradient(
            sample_qr_image,
            "#FF0000",
            "#0000FF",
            direction='diagonal'
        )
        
        assert result is not None
    
    def test_add_frame(self, sample_qr_image):
        """Test frame addition."""
        beautifier = QRBeautifier()
        result = beautifier.add_frame(
            sample_qr_image,
            frame_width=20,
            frame_color="white"
        )
        
        assert result is not None
        # Frame should make the image larger
        assert result.size[0] > sample_qr_image.size[0]
        assert result.size[1] > sample_qr_image.size[1]
    
    def test_add_text(self, sample_qr_image):
        """Test text label addition."""
        beautifier = QRBeautifier()
        result = beautifier.add_text(
            sample_qr_image,
            text="Scan Me",
            position='bottom'
        )
        
        assert result is not None
        # Text should make the image taller
        assert result.size[1] > sample_qr_image.size[1]
    
    def test_apply_style_preset(self, sample_qr_image):
        """Test style preset application."""
        beautifier = QRBeautifier()
        
        for preset in ['default', 'modern', 'elegant', 'playful']:
            result = beautifier.apply_style_preset(sample_qr_image, preset)
            assert result is not None
    
    def test_parse_color_hex(self):
        """Test hex color parsing."""
        beautifier = QRBeautifier()
        
        result = beautifier._parse_color("#FF0000")
        assert result == (255, 0, 0)
        
        result = beautifier._parse_color("#00FF00")
        assert result == (0, 255, 0)
    
    def test_parse_color_name(self):
        """Test color name parsing."""
        beautifier = QRBeautifier()
        
        result = beautifier._parse_color("red")
        assert result == (255, 0, 0)
        
        result = beautifier._parse_color("blue")
        assert result == (0, 0, 255)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
