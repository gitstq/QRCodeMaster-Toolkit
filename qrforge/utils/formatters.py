"""
Formatters for QRForge
======================

Provides formatting utilities for various QR code data types.
"""

from typing import Optional


def format_wifi(
    ssid: str,
    password: str,
    security: str = "WPA",
    hidden: bool = False
) -> str:
    """
    Format WiFi configuration string for QR code.
    
    Args:
        ssid: WiFi network name
        password: WiFi password
        security: Security type (WPA, WEP, nopass)
        hidden: Whether network is hidden
        
    Returns:
        Formatted WiFi string
    """
    hidden_str = "H:true;" if hidden else ""
    return f"WIFI:T:{security};S:{ssid};P:{password};{hidden_str};"


def format_vcard(
    name: str,
    phone: Optional[str] = None,
    email: Optional[str] = None,
    organization: Optional[str] = None,
    url: Optional[str] = None,
    address: Optional[str] = None,
    title: Optional[str] = None
) -> str:
    """
    Format vCard string for QR code.
    
    Args:
        name: Full name
        phone: Phone number
        email: Email address
        organization: Organization name
        url: Website URL
        address: Physical address
        title: Job title
        
    Returns:
        Formatted vCard string
    """
    lines = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        f"FN:{name}"
    ]
    
    # Split name into family and given name
    name_parts = name.split()
    if len(name_parts) >= 2:
        lines.append(f"N:{name_parts[-1]};{' '.join(name_parts[:-1])};;;")
    else:
        lines.append(f"N:{name};;;;")
    
    if phone:
        lines.append(f"TEL:{phone}")
    if email:
        lines.append(f"EMAIL:{email}")
    if organization:
        lines.append(f"ORG:{organization}")
    if title:
        lines.append(f"TITLE:{title}")
    if url:
        lines.append(f"URL:{url}")
    if address:
        lines.append(f"ADR:;;{address};;;;")
    
    lines.append("END:VCARD")
    return "\n".join(lines)


def format_email(
    to: str,
    subject: Optional[str] = None,
    body: Optional[str] = None,
    cc: Optional[str] = None,
    bcc: Optional[str] = None
) -> str:
    """
    Format email string for QR code.
    
    Args:
        to: Recipient email
        subject: Email subject
        body: Email body
        cc: CC recipient
        bcc: BCC recipient
        
    Returns:
        Formatted email string
    """
    data = f"mailto:{to}"
    params = []
    
    if subject:
        params.append(f"subject={subject}")
    if body:
        params.append(f"body={body}")
    if cc:
        params.append(f"cc={cc}")
    if bcc:
        params.append(f"bcc={bcc}")
    
    if params:
        data += "?" + "&".join(params)
    
    return data


def format_sms(phone: str, message: Optional[str] = None) -> str:
    """
    Format SMS string for QR code.
    
    Args:
        phone: Phone number
        message: SMS message content
        
    Returns:
        Formatted SMS string
    """
    data = f"sms:{phone}"
    if message:
        data += f"?body={message}"
    return data


def format_geo(
    latitude: float,
    longitude: float,
    altitude: Optional[float] = None
) -> str:
    """
    Format geographic location string for QR code.
    
    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        altitude: Optional altitude
        
    Returns:
        Formatted geo string
    """
    if altitude is not None:
        return f"geo:{latitude},{longitude},{altitude}"
    return f"geo:{latitude},{longitude}"


def format_event(
    title: str,
    start: str,
    end: str,
    location: Optional[str] = None,
    description: Optional[str] = None,
    url: Optional[str] = None
) -> str:
    """
    Format calendar event string for QR code.
    
    Args:
        title: Event title
        start: Start datetime (YYYYMMDDTHHMMSS format)
        end: End datetime (YYYYMMDDTHHMMSS format)
        location: Event location
        description: Event description
        url: Event URL
        
    Returns:
        Formatted event string
    """
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "BEGIN:VEVENT",
        f"SUMMARY:{title}",
        f"DTSTART:{start}",
        f"DTEND:{end}"
    ]
    
    if location:
        lines.append(f"LOCATION:{location}")
    if description:
        lines.append(f"DESCRIPTION:{description}")
    if url:
        lines.append(f"URL:{url}")
    
    lines.extend(["END:VEVENT", "END:VCALENDAR"])
    return "\n".join(lines)
