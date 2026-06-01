"""
Tests for QRForge Generator Module
==================================
"""

import pytest
from pathlib import Path
import tempfile
from PIL import Image

from qrforge.core.generator import QRGenerator


class TestQRGenerator:
    """Test cases for QRGenerator class."""
    
    def test_generate_basic_qr(self):
        """Test basic QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate("https://example.com")
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
        assert qr_image.size[0] > 0
        assert qr_image.size[1] > 0
    
    def test_generate_qr_with_output(self):
        """Test QR code generation with file output."""
        generator = QRGenerator()
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            output_path = f.name
        
        try:
            qr_image = generator.generate("https://example.com", output_path=output_path)
            
            assert Path(output_path).exists()
            assert Path(output_path).stat().st_size > 0
        finally:
            Path(output_path).unlink(missing_ok=True)
    
    def test_generate_wifi_qr(self):
        """Test WiFi QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate_wifi(
            ssid="TestWiFi",
            password="secret123",
            security="WPA"
        )
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
    
    def test_generate_vcard_qr(self):
        """Test vCard QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate_vcard(
            name="John Doe",
            phone="+1234567890",
            email="john@example.com"
        )
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
    
    def test_generate_email_qr(self):
        """Test email QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate_email(
            to="test@example.com",
            subject="Hello",
            body="World"
        )
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
    
    def test_generate_sms_qr(self):
        """Test SMS QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate_sms(
            phone="+1234567890",
            message="Hello"
        )
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
    
    def test_generate_geo_qr(self):
        """Test geographic location QR code generation."""
        generator = QRGenerator()
        qr_image = generator.generate_geo(
            latitude=37.7749,
            longitude=-122.4194
        )
        
        assert qr_image is not None
        assert isinstance(qr_image, Image.Image)
    
    def test_error_correction_levels(self):
        """Test different error correction levels."""
        for level in ['L', 'M', 'Q', 'H']:
            generator = QRGenerator(error_correction=level)
            qr_image = generator.generate("Test")
            
            assert qr_image is not None
    
    def test_custom_colors(self):
        """Test custom fill and background colors."""
        generator = QRGenerator(
            fill_color="blue",
            back_color="yellow"
        )
        qr_image = generator.generate("Test")
        
        assert qr_image is not None
    
    def test_custom_size(self):
        """Test custom box size and border."""
        generator = QRGenerator(
            box_size=20,
            border=2
        )
        qr_image = generator.generate("Test")
        
        assert qr_image is not None
    
    def test_batch_generation(self):
        """Test batch QR code generation."""
        generator = QRGenerator()
        
        with tempfile.TemporaryDirectory() as temp_dir:
            data_list = ["Data1", "Data2", "Data3"]
            files = generator.generate_batch(data_list, temp_dir, prefix="test")
            
            assert len(files) == 3
            for file_path in files:
                assert Path(file_path).exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
