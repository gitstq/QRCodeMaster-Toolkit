"""
QR Code Generator Module
========================

Provides comprehensive QR code generation capabilities with support
for multiple data types and customization options.
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
from typing import Optional, Union, Dict, Any
from pathlib import Path
from io import BytesIO
import json

from PIL import Image


class QRGenerator:
    """
    Professional QR Code Generator with advanced features.
    
    Features:
    - Multiple data types (URL, text, WiFi, vCard, email, etc.)
    - Customizable error correction levels
    - Size and color customization
    - Output in multiple formats (PNG, SVG, PDF)
    
    Example:
        >>> generator = QRGenerator()
        >>> qr_image = generator.generate("https://example.com")
        >>> qr_image.save("qrcode.png")
    """
    
    ERROR_CORRECTION_LEVELS = {
        'L': ERROR_CORRECT_L,  # ~7% correction
        'M': ERROR_CORRECT_M,  # ~15% correction
        'Q': ERROR_CORRECT_Q,  # ~25% correction
        'H': ERROR_CORRECT_H,  # ~30% correction
    }
    
    def __init__(
        self,
        version: Optional[int] = None,
        error_correction: str = 'M',
        box_size: int = 10,
        border: int = 4,
        fill_color: str = "black",
        back_color: str = "white"
    ):
        """
        Initialize QR Generator with customization options.
        
        Args:
            version: QR code version (1-40). None for auto.
            error_correction: Error correction level ('L', 'M', 'Q', 'H')
            box_size: Size of each box in pixels
            border: Border size in boxes
            fill_color: Color of QR code modules
            back_color: Background color
        """
        self.version = version
        self.error_correction = self.ERROR_CORRECTION_LEVELS.get(error_correction.upper(), ERROR_CORRECT_M)
        self.box_size = box_size
        self.border = border
        self.fill_color = fill_color
        self.back_color = back_color
    
    def generate(
        self,
        data: str,
        output_path: Optional[Union[str, Path]] = None,
        format: str = "PNG",
        **kwargs
    ) -> Image.Image:
        """
        Generate a QR code from the given data.
        
        Args:
            data: The data to encode in the QR code
            output_path: Optional path to save the QR code
            format: Output format (PNG, SVG, PDF)
            **kwargs: Additional customization options
            
        Returns:
            PIL Image object of the QR code
        """
        qr = qrcode.QRCode(
            version=kwargs.get('version', self.version),
            error_correction=kwargs.get('error_correction', self.error_correction),
            box_size=kwargs.get('box_size', self.box_size),
            border=kwargs.get('border', self.border),
        )
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(
            fill_color=kwargs.get('fill_color', self.fill_color),
            back_color=kwargs.get('back_color', self.back_color)
        )
        
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            img.save(output_path, format=format.upper())
        
        return img
    
    def generate_wifi(
        self,
        ssid: str,
        password: str,
        security: str = "WPA",
        hidden: bool = False,
        **kwargs
    ) -> Image.Image:
        """
        Generate a WiFi configuration QR code.
        
        Args:
            ssid: WiFi network name
            password: WiFi password
            security: Security type (WPA, WEP, nopass)
            hidden: Whether the network is hidden
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the WiFi QR code
        """
        hidden_str = "H:true" if hidden else ""
        data = f"WIFI:T:{security};S:{ssid};P:{password};;{hidden_str}"
        return self.generate(data, **kwargs)
    
    def generate_vcard(
        self,
        name: str,
        phone: Optional[str] = None,
        email: Optional[str] = None,
        organization: Optional[str] = None,
        url: Optional[str] = None,
        address: Optional[str] = None,
        **kwargs
    ) -> Image.Image:
        """
        Generate a vCard QR code for contact information.
        
        Args:
            name: Full name
            phone: Phone number
            email: Email address
            organization: Company/organization name
            url: Website URL
            address: Physical address
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the vCard QR code
        """
        vcard_lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{name}"]
        
        if phone:
            vcard_lines.append(f"TEL:{phone}")
        if email:
            vcard_lines.append(f"EMAIL:{email}")
        if organization:
            vcard_lines.append(f"ORG:{organization}")
        if url:
            vcard_lines.append(f"URL:{url}")
        if address:
            vcard_lines.append(f"ADR:;;{address};;;;")
        
        vcard_lines.append("END:VCARD")
        data = "\n".join(vcard_lines)
        return self.generate(data, **kwargs)
    
    def generate_email(
        self,
        to: str,
        subject: Optional[str] = None,
        body: Optional[str] = None,
        **kwargs
    ) -> Image.Image:
        """
        Generate an email QR code.
        
        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body content
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the email QR code
        """
        data = f"mailto:{to}"
        params = []
        if subject:
            params.append(f"subject={subject}")
        if body:
            params.append(f"body={body}")
        if params:
            data += "?" + "&".join(params)
        return self.generate(data, **kwargs)
    
    def generate_sms(
        self,
        phone: str,
        message: Optional[str] = None,
        **kwargs
    ) -> Image.Image:
        """
        Generate an SMS QR code.
        
        Args:
            phone: Phone number
            message: SMS message content
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the SMS QR code
        """
        data = f"sms:{phone}"
        if message:
            data += f"?body={message}"
        return self.generate(data, **kwargs)
    
    def generate_geo(
        self,
        latitude: float,
        longitude: float,
        altitude: Optional[float] = None,
        **kwargs
    ) -> Image.Image:
        """
        Generate a geographic location QR code.
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            altitude: Optional altitude
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the geo QR code
        """
        if altitude:
            data = f"geo:{latitude},{longitude},{altitude}"
        else:
            data = f"geo:{latitude},{longitude}"
        return self.generate(data, **kwargs)
    
    def generate_event(
        self,
        title: str,
        start: str,
        end: str,
        location: Optional[str] = None,
        description: Optional[str] = None,
        **kwargs
    ) -> Image.Image:
        """
        Generate a calendar event QR code.
        
        Args:
            title: Event title
            start: Start datetime (YYYYMMDDTHHMMSS format)
            end: End datetime (YYYYMMDDTHHMMSS format)
            location: Event location
            description: Event description
            **kwargs: Additional options for generate()
            
        Returns:
            PIL Image object of the event QR code
        """
        event_lines = [
            "BEGIN:VEVENT",
            f"SUMMARY:{title}",
            f"DTSTART:{start}",
            f"DTEND:{end}",
        ]
        if location:
            event_lines.append(f"LOCATION:{location}")
        if description:
            event_lines.append(f"DESCRIPTION:{description}")
        event_lines.append("END:VEVENT")
        
        data = "BEGIN:VCALENDAR\nVERSION:2.0\n" + "\n".join(event_lines) + "\nEND:VCALENDAR"
        return self.generate(data, **kwargs)
    
    def generate_batch(
        self,
        data_list: list,
        output_dir: Union[str, Path],
        prefix: str = "qr",
        **kwargs
    ) -> list:
        """
        Generate multiple QR codes in batch.
        
        Args:
            data_list: List of data strings to encode
            output_dir: Directory to save QR codes
            prefix: Filename prefix
            **kwargs: Additional options for generate()
            
        Returns:
            List of generated file paths
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        generated_files = []
        for i, data in enumerate(data_list, 1):
            filename = f"{prefix}_{i:04d}.png"
            output_path = output_dir / filename
            self.generate(data, output_path=output_path, **kwargs)
            generated_files.append(str(output_path))
        
        return generated_files
