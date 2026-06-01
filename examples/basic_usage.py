"""
QRForge Example Scripts
=======================

This module contains example usage of QRForge.
"""

from qrforge import QRGenerator, QRDecoder, QRBeautifier
from PIL import Image


def example_basic_generation():
    """Basic QR code generation example."""
    print("=== Basic QR Code Generation ===")
    
    generator = QRGenerator()
    
    # Generate a simple URL QR code
    qr_image = generator.generate("https://github.com/gitstq/QRForge")
    qr_image.save("example_basic.png")
    print("✅ Generated: example_basic.png")


def example_wifi_qr():
    """WiFi QR code generation example."""
    print("\n=== WiFi QR Code Generation ===")
    
    generator = QRGenerator()
    
    # Generate a WiFi configuration QR code
    qr_image = generator.generate_wifi(
        ssid="MyWiFiNetwork",
        password="MySecretPassword",
        security="WPA",
        hidden=False
    )
    qr_image.save("example_wifi.png")
    print("✅ Generated: example_wifi.png")


def example_vcard_qr():
    """vCard QR code generation example."""
    print("\n=== vCard QR Code Generation ===")
    
    generator = QRGenerator()
    
    # Generate a contact card QR code
    qr_image = generator.generate_vcard(
        name="John Doe",
        phone="+1-234-567-8900",
        email="john.doe@example.com",
        organization="ACME Corporation",
        url="https://example.com"
    )
    qr_image.save("example_vcard.png")
    print("✅ Generated: example_vcard.png")


def example_email_qr():
    """Email QR code generation example."""
    print("\n=== Email QR Code Generation ===")
    
    generator = QRGenerator()
    
    # Generate an email QR code
    qr_image = generator.generate_email(
        to="recipient@example.com",
        subject="Hello from QRForge!",
        body="This is a test email generated from QRForge."
    )
    qr_image.save("example_email.png")
    print("✅ Generated: example_email.png")


def example_gradient_qr():
    """Gradient QR code generation example."""
    print("\n=== Gradient QR Code Generation ===")
    
    generator = QRGenerator()
    beautifier = QRBeautifier()
    
    # Generate and beautify with gradient
    qr_image = generator.generate("https://github.com/gitstq/QRForge")
    qr_image = beautifier.apply_gradient(qr_image, "#FF6B6B", "#4ECDC4")
    qr_image.save("example_gradient.png")
    print("✅ Generated: example_gradient.png")


def example_styled_qr():
    """Styled QR code generation example."""
    print("\n=== Styled QR Code Generation ===")
    
    generator = QRGenerator()
    beautifier = QRBeautifier()
    
    # Generate with rounded modules
    qr_image = generator.generate("https://github.com/gitstq/QRForge")
    qr_image = beautifier.apply_rounded_modules(qr_image)
    qr_image = beautifier.add_frame(qr_image, frame_width=15, frame_color="#F0F0F0")
    qr_image.save("example_styled.png")
    print("✅ Generated: example_styled.png")


def example_batch_generation():
    """Batch QR code generation example."""
    print("\n=== Batch QR Code Generation ===")
    
    generator = QRGenerator()
    
    # Generate multiple QR codes
    data_list = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",
        "https://example.com/page4",
        "https://example.com/page5"
    ]
    
    import tempfile
    import os
    
    with tempfile.TemporaryDirectory() as temp_dir:
        files = generator.generate_batch(data_list, temp_dir, prefix="batch")
        print(f"✅ Generated {len(files)} QR codes in: {temp_dir}")


def example_decode_qr():
    """QR code decoding example."""
    print("\n=== QR Code Decoding ===")
    
    # First generate a QR code
    generator = QRGenerator()
    generator.generate("https://github.com/gitstq/QRForge", output_path="example_to_decode.png")
    
    # Then decode it
    decoder = QRDecoder()
    try:
        result = decoder.decode("example_to_decode.png")
        print(f"✅ Decoded content: {result}")
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    """Run all examples."""
    print("🔲 QRForge Examples\n")
    
    example_basic_generation()
    example_wifi_qr()
    example_vcard_qr()
    example_email_qr()
    example_gradient_qr()
    example_styled_qr()
    example_batch_generation()
    example_decode_qr()
    
    print("\n✨ All examples completed!")


if __name__ == "__main__":
    main()
