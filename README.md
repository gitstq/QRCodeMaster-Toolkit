<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange?style=for-the-badge" alt="Version">
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README_zh-CN.md">简体中文</a> | <a href="README_zh-TW.md">繁體中文</a>
</p>

<h1 align="center">🔲 QRCodeMaster-Toolkit</h1>

<p align="center">
  <strong>Professional QR Code Generation, Decoding, and Beautification Toolkit</strong>
</p>

<p align="center">
  A comprehensive, production-ready Python toolkit for all your QR code needs.<br>
  Generate, decode, and beautify QR codes with ease!
</p>

---

## 🎉 Project Introduction

**QRCodeMaster-Toolkit** is a professional-grade QR code toolkit that provides comprehensive solutions for QR code generation, decoding, and beautification. Whether you need to create simple URL QR codes, WiFi configuration codes, contact cards, or stunning gradient-styled QR codes, this toolkit has you covered!

### 💡 Why QRCodeMaster-Toolkit?

- **🚀 Easy to Use** - Simple API design, get started in minutes
- **🎨 Beautiful Output** - Built-in beautification features for stunning QR codes
- **📦 Multiple Formats** - Support for URL, WiFi, vCard, Email, SMS, Geo, and more
- **🔧 Flexible Configuration** - Customizable colors, sizes, error correction levels
- **🌐 REST API Ready** - FastAPI-based API for integration
- **💻 CLI Support** - Powerful command-line interface

---

## ✨ Core Features

### 🔹 QR Code Generation
- **Basic QR Codes** - URLs, text, any data
- **WiFi QR Codes** - One-click WiFi configuration
- **vCard QR Codes** - Contact information sharing
- **Email QR Codes** - Pre-filled email templates
- **SMS QR Codes** - Quick message sending
- **Geo QR Codes** - Location sharing
- **Event QR Codes** - Calendar event sharing

### 🔹 QR Code Beautification
- **🎨 Gradient Colors** - Apply beautiful gradient effects
- **🖼️ Logo Embedding** - Add your brand logo
- **⭕ Custom Shapes** - Rounded, circular modules
- **🖼️ Frame Styling** - Decorative borders
- **📝 Text Labels** - Add descriptions

### 🔹 QR Code Decoding
- **📷 Image Decoding** - Decode from image files
- **🔢 Batch Processing** - Process multiple QR codes
- **📊 Metadata Support** - Get detailed decoding info

### 🔹 Developer Features
- **🔌 REST API** - FastAPI-based web service
- **💻 CLI Tool** - Command-line interface
- **📚 Python Library** - Import and use in your projects

---

## 🚀 Quick Start

### 📋 Requirements
- Python 3.8 or higher
- pip package manager

### 📦 Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/QRCodeMaster-Toolkit.git
cd QRCodeMaster-Toolkit

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

### 🎯 Basic Usage

#### Python API

```python
from qrforge import QRGenerator, QRBeautifier

# Create a basic QR code
generator = QRGenerator()
qr_image = generator.generate("https://github.com/gitstq/QRCodeMaster-Toolkit")
qr_image.save("qrcode.png")

# Generate a WiFi QR code
wifi_qr = generator.generate_wifi(
    ssid="MyWiFi",
    password="secret123",
    security="WPA"
)
wifi_qr.save("wifi_qr.png")

# Generate a vCard QR code
vcard_qr = generator.generate_vcard(
    name="John Doe",
    phone="+1234567890",
    email="john@example.com"
)
vcard_qr.save("contact.png")

# Apply gradient beautification
beautifier = QRBeautifier()
styled_qr = beautifier.apply_gradient(qr_image, "#FF6B6B", "#4ECDC4")
styled_qr.save("gradient_qr.png")
```

#### Command Line Interface

```bash
# Generate a basic QR code
qrforge generate "https://example.com" -o qrcode.png

# Generate a WiFi QR code
qrforge wifi --ssid "MyWiFi" --password "secret123" -o wifi.png

# Generate a vCard QR code
qrforge vcard --name "John Doe" --phone "+1234567890" -o contact.png

# Decode a QR code
qrforge decode qrcode.png

# Generate with gradient
qrforge generate "https://example.com" --gradient "#FF0000" "#0000FF" -o gradient.png
```

#### REST API

```bash
# Start the API server
uvicorn qrforge.api.routes:app --host 0.0.0.0 --port 8000

# Generate QR code via API
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"data": "https://example.com", "size": 10}' \
  --output qrcode.png
```

---

## 📖 Detailed Usage Guide

### 🔧 Generator Options

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `version` | int | None | QR version (1-40), auto if None |
| `error_correction` | str | 'M' | Error correction: L/M/Q/H |
| `box_size` | int | 10 | Size of each module in pixels |
| `border` | int | 4 | Border width in modules |
| `fill_color` | str | 'black' | QR code color |
| `back_color` | str | 'white' | Background color |

### 🎨 Beautification Options

```python
from qrforge import QRGenerator, QRBeautifier

generator = QRGenerator()
beautifier = QRBeautifier()

# Generate base QR code
qr = generator.generate("https://example.com")

# Apply gradient (horizontal, vertical, diagonal)
qr = beautifier.apply_gradient(qr, "#FF0000", "#0000FF", direction='horizontal')

# Embed a logo
qr = beautifier.embed_logo(qr, "logo.png", size_ratio=0.2)

# Apply rounded modules
qr = beautifier.apply_rounded_modules(qr)

# Apply circular modules
qr = beautifier.apply_circle_modules(qr)

# Add a frame
qr = beautifier.add_frame(qr, frame_width=20, frame_color="white")

# Add text label
qr = beautifier.add_text(qr, "Scan Me!", position='bottom')
```

### 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/generate` | POST | Generate QR code |
| `/wifi` | POST | Generate WiFi QR |
| `/vcard` | POST | Generate vCard QR |
| `/email` | POST | Generate Email QR |
| `/decode` | POST | Decode QR from image |
| `/batch` | POST | Batch generation |
| `/health` | GET | Health check |

---

## 💡 Design Philosophy

### 🏗️ Architecture
- **Modular Design** - Separate modules for generation, decoding, and beautification
- **Extensible** - Easy to add new QR code types and styles
- **Production-Ready** - Comprehensive error handling and validation

### 🔮 Future Plans
- [ ] SVG output format support
- [ ] PDF export functionality
- [ ] More QR code styles (animated, 3D)
- [ ] Web UI dashboard
- [ ] Mobile app integration

---

## 📦 Deployment

### Docker Deployment

```bash
# Build the image
docker build -t qrcodemaster-toolkit .

# Run the container
docker run -p 8000:8000 qrcodemaster-toolkit
```

### Production Deployment

```bash
# Install with production dependencies
pip install -e ".[prod]"

# Run with Gunicorn
gunicorn qrforge.api.routes:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Commit Convention
We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:
- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation updates
- `refactor:` Code refactoring
- `test:` Test additions/updates

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>

<p align="center">
  ⭐ If you find this project useful, please give it a star! ⭐
</p>
