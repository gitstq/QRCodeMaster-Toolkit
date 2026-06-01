"""
Tests for QRForge Decoder Module
================================
"""

import pytest
from pathlib import Path
import tempfile
from PIL import Image

from qrforge.core.generator import QRGenerator
from qrforge.core.decoder import QRDecoder


class TestQRDecoder:
    """Test cases for QRDecoder class."""
    
    @pytest.fixture
    def sample_qr_image(self):
        """Create a sample QR code image for testing."""
        generator = QRGenerator()
        qr_image = generator.generate("https://example.com")
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            output_path = f.name
        
        qr_image.save(output_path)
        yield output_path
        
        Path(output_path).unlink(missing_ok=True)
    
    def test_decode_basic_qr(self, sample_qr_image):
        """Test basic QR code decoding."""
        decoder = QRDecoder()
        result = decoder.decode(sample_qr_image)
        
        assert result == "https://example.com"
    
    def test_decode_with_metadata(self, sample_qr_image):
        """Test QR code decoding with metadata."""
        decoder = QRDecoder()
        result = decoder.decode(sample_qr_image, return_metadata=True)
        
        assert isinstance(result, dict)
        assert result['content'] == "https://example.com"
        assert result['format'] == 'QR_CODE'
    
    def test_decode_wifi_qr(self):
        """Test WiFi QR code decoding."""
        generator = QRGenerator()
        decoder = QRDecoder()
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            output_path = f.name
        
        try:
            qr_image = generator.generate_wifi("TestSSID", "password123", "WPA")
            qr_image.save(output_path)
            
            result = decoder.decode(output_path)
            assert "WIFI:" in result
            assert "TestSSID" in result
        finally:
            Path(output_path).unlink(missing_ok=True)
    
    def test_decode_vcard_qr(self):
        """Test vCard QR code decoding."""
        generator = QRGenerator()
        decoder = QRDecoder()
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            output_path = f.name
        
        try:
            qr_image = generator.generate_vcard("John Doe", "+1234567890")
            qr_image.save(output_path)
            
            result = decoder.decode(output_path)
            assert "BEGIN:VCARD" in result
            assert "John Doe" in result
        finally:
            Path(output_path).unlink(missing_ok=True)
    
    def test_decode_file_not_found(self):
        """Test decoding non-existent file."""
        decoder = QRDecoder()
        
        with pytest.raises(FileNotFoundError):
            decoder.decode("/nonexistent/path.png")
    
    def test_decode_from_bytes(self):
        """Test decoding from image bytes."""
        generator = QRGenerator()
        decoder = QRDecoder()
        
        qr_image = generator.generate("Test data")
        
        from io import BytesIO
        buffer = BytesIO()
        qr_image.save(buffer, format='PNG')
        buffer.seek(0)
        
        result = decoder.decode_from_bytes(buffer.getvalue())
        assert result == "Test data"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
