"""
QRForge REST API Module
=======================

Provides a FastAPI-based REST API for QR code operations.
"""

from fastapi import FastAPI, File, UploadFile, Query, HTTPException, BackgroundTasks
from fastapi.responses import Response, FileResponse
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from pathlib import Path
import io
import uuid
import tempfile
from enum import Enum

from ..core.generator import QRGenerator
from ..core.decoder import QRDecoder
from ..core.beautifier import QRBeautifier


app = FastAPI(
    title="QRForge API",
    description="Professional QR Code Generation and Decoding API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


class ErrorCorrectionLevel(str, Enum):
    L = "L"
    M = "M"
    Q = "Q"
    H = "H"


class ModuleStyle(str, Enum):
    SQUARE = "square"
    ROUNDED = "rounded"
    CIRCLE = "circle"


class QRGenerateRequest(BaseModel):
    """Request model for QR code generation."""
    data: str = Field(..., description="Data to encode in QR code")
    size: int = Field(10, ge=1, le=50, description="Box size in pixels")
    border: int = Field(4, ge=0, le=20, description="Border size in boxes")
    error_correction: ErrorCorrectionLevel = Field(ErrorCorrectionLevel.M, description="Error correction level")
    fill_color: str = Field("black", description="QR code color")
    back_color: str = Field("white", description="Background color")
    gradient_start: Optional[str] = Field(None, description="Gradient start color")
    gradient_end: Optional[str] = Field(None, description="Gradient end color")
    style: ModuleStyle = Field(ModuleStyle.SQUARE, description="Module style")


class WiFiQRRequest(BaseModel):
    """Request model for WiFi QR code generation."""
    ssid: str = Field(..., description="WiFi network name")
    password: str = Field(..., description="WiFi password")
    security: str = Field("WPA", description="Security type (WPA, WEP, nopass)")
    hidden: bool = Field(False, description="Whether network is hidden")
    size: int = Field(10, ge=1, le=50)
    border: int = Field(4, ge=0, le=20)


class VCardQRRequest(BaseModel):
    """Request model for vCard QR code generation."""
    name: str = Field(..., description="Full name")
    phone: Optional[str] = Field(None, description="Phone number")
    email: Optional[EmailStr] = Field(None, description="Email address")
    organization: Optional[str] = Field(None, description="Organization name")
    url: Optional[str] = Field(None, description="Website URL")
    address: Optional[str] = Field(None, description="Physical address")
    size: int = Field(10, ge=1, le=50)
    border: int = Field(4, ge=0, le=20)


class EmailQRRequest(BaseModel):
    """Request model for email QR code generation."""
    to: EmailStr = Field(..., description="Recipient email address")
    subject: Optional[str] = Field(None, description="Email subject")
    body: Optional[str] = Field(None, description="Email body")
    size: int = Field(10, ge=1, le=50)
    border: int = Field(4, ge=0, le=20)


class DecodeResponse(BaseModel):
    """Response model for QR code decoding."""
    content: str
    format: str
    status: str = "success"


@app.get("/")
async def root():
    """API root endpoint."""
    return {
        "name": "QRForge API",
        "version": "1.0.0",
        "description": "Professional QR Code Generation and Decoding API",
        "endpoints": {
            "generate": "/generate",
            "wifi": "/wifi",
            "vcard": "/vcard",
            "email": "/email",
            "decode": "/decode",
            "docs": "/docs"
        }
    }


@app.post("/generate")
async def generate_qr(request: QRGenerateRequest):
    """
    Generate a QR code from text data.
    
    Returns the QR code as a PNG image.
    """
    generator = QRGenerator(
        box_size=request.size,
        border=request.border,
        error_correction=request.error_correction.value,
        fill_color=request.fill_color,
        back_color=request.back_color
    )
    
    qr_image = generator.generate(request.data)
    
    # Apply beautification if requested
    if request.gradient_start and request.gradient_end:
        beautifier = QRBeautifier()
        qr_image = beautifier.apply_gradient(qr_image, request.gradient_start, request.gradient_end)
    
    if request.style != ModuleStyle.SQUARE:
        beautifier = QRBeautifier()
        if request.style == ModuleStyle.ROUNDED:
            qr_image = beautifier.apply_rounded_modules(qr_image)
        elif request.style == ModuleStyle.CIRCLE:
            qr_image = beautifier.apply_circle_modules(qr_image)
    
    # Convert to bytes
    img_bytes = io.BytesIO()
    qr_image.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return Response(content=img_bytes.getvalue(), media_type="image/png")


@app.post("/wifi")
async def generate_wifi_qr(request: WiFiQRRequest):
    """
    Generate a WiFi configuration QR code.
    
    Returns the QR code as a PNG image.
    """
    generator = QRGenerator(
        box_size=request.size,
        border=request.border
    )
    
    qr_image = generator.generate_wifi(
        ssid=request.ssid,
        password=request.password,
        security=request.security,
        hidden=request.hidden
    )
    
    img_bytes = io.BytesIO()
    qr_image.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return Response(content=img_bytes.getvalue(), media_type="image/png")


@app.post("/vcard")
async def generate_vcard_qr(request: VCardQRRequest):
    """
    Generate a vCard contact QR code.
    
    Returns the QR code as a PNG image.
    """
    generator = QRGenerator(
        box_size=request.size,
        border=request.border
    )
    
    qr_image = generator.generate_vcard(
        name=request.name,
        phone=request.phone,
        email=request.email,
        organization=request.organization,
        url=request.url,
        address=request.address
    )
    
    img_bytes = io.BytesIO()
    qr_image.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return Response(content=img_bytes.getvalue(), media_type="image/png")


@app.post("/email")
async def generate_email_qr(request: EmailQRRequest):
    """
    Generate an email QR code.
    
    Returns the QR code as a PNG image.
    """
    generator = QRGenerator(
        box_size=request.size,
        border=request.border
    )
    
    qr_image = generator.generate_email(
        to=request.to,
        subject=request.subject,
        body=request.body
    )
    
    img_bytes = io.BytesIO()
    qr_image.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return Response(content=img_bytes.getvalue(), media_type="image/png")


@app.post("/decode", response_model=DecodeResponse)
async def decode_qr(file: UploadFile = File(...)):
    """
    Decode a QR code from an uploaded image.
    
    Returns the decoded content.
    """
    if not file.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Read image bytes
    image_bytes = await file.read()
    
    decoder = QRDecoder()
    
    try:
        content = decoder.decode_from_bytes(image_bytes)
        return DecodeResponse(
            content=content,
            format="QR_CODE",
            status="success"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not decode QR code: {str(e)}")


@app.post("/batch")
async def batch_generate(
    data_list: List[str],
    size: int = Query(10, ge=1, le=50),
    border: int = Query(4, ge=0, le=20)
):
    """
    Generate multiple QR codes in batch.
    
    Returns a list of base64-encoded PNG images.
    """
    import base64
    
    generator = QRGenerator(box_size=size, border=border)
    results = []
    
    for data in data_list:
        qr_image = generator.generate(data)
        img_bytes = io.BytesIO()
        qr_image.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        results.append({
            "data": data,
            "image": base64.b64encode(img_bytes.getvalue()).decode()
        })
    
    return {"count": len(results), "results": results}


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "qrforge-api"}
