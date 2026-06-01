"""
QRForge Command Line Interface
===============================

Provides a powerful CLI for QR code generation, decoding, and beautification.
"""

import click
from pathlib import Path
from typing import Optional
import json
import sys

from ..core.generator import QRGenerator
from ..core.decoder import QRDecoder
from ..core.beautifier import QRBeautifier


@click.group()
@click.version_option(version='1.0.0', prog_name='qrforge')
def cli():
    """
    🔲 QRForge - Professional QR Code Toolkit
    
    A comprehensive tool for generating, decoding, and beautifying QR codes.
    
    Examples:
        qrforge generate "https://example.com" -o qrcode.png
        qrforge decode qrcode.png
        qrforge wifi --ssid "MyWiFi" --password "secret123"
    """
    pass


@cli.command()
@click.argument('data')
@click.option('-o', '--output', type=click.Path(), help='Output file path')
@click.option('-s', '--size', default=10, help='Box size (default: 10)')
@click.option('-b', '--border', default=4, help='Border size (default: 4)')
@click.option('-e', '--error-correction', type=click.Choice(['L', 'M', 'Q', 'H']), default='M',
              help='Error correction level (default: M)')
@click.option('-f', '--fill-color', default='black', help='Fill color (default: black)')
@click.option('-c', '--back-color', default='white', help='Background color (default: white)')
@click.option('--gradient', nargs=2, help='Apply gradient colors (start_color end_color)')
@click.option('--logo', type=click.Path(exists=True), help='Logo image to embed')
@click.option('--style', type=click.Choice(['square', 'rounded', 'circle']), default='square',
              help='Module style (default: square)')
def generate(data: str, output: Optional[str], size: int, border: int, 
             error_correction: str, fill_color: str, back_color: str,
             gradient: Optional[tuple], logo: Optional[str], style: str):
    """
    Generate a QR code from text data.
    
    DATA: The text or URL to encode in the QR code.
    """
    generator = QRGenerator(
        box_size=size,
        border=border,
        error_correction=error_correction,
        fill_color=fill_color,
        back_color=back_color
    )
    
    qr_image = generator.generate(data)
    
    # Apply beautification if requested
    if gradient or logo or style != 'square':
        beautifier = QRBeautifier()
        
        if style == 'rounded':
            qr_image = beautifier.apply_rounded_modules(qr_image)
        elif style == 'circle':
            qr_image = beautifier.apply_circle_modules(qr_image)
        
        if gradient:
            qr_image = beautifier.apply_gradient(qr_image, gradient[0], gradient[1])
        
        if logo:
            qr_image = beautifier.embed_logo(qr_image, logo)
    
    if output:
        qr_image.save(output)
        click.echo(f"✅ QR code saved to: {output}")
    else:
        # Output to stdout as base64
        import base64
        from io import BytesIO
        buffer = BytesIO()
        qr_image.save(buffer, format='PNG')
        img_str = base64.b64encode(buffer.getvalue()).decode()
        click.echo(img_str)


@cli.command()
@click.argument('image_path', type=click.Path(exists=True))
@click.option('-j', '--json-output', is_flag=True, help='Output as JSON')
def decode(image_path: str, json_output: bool):
    """
    Decode a QR code from an image file.
    
    IMAGE_PATH: Path to the image file containing the QR code.
    """
    decoder = QRDecoder()
    
    try:
        if json_output:
            result = decoder.decode(image_path, return_metadata=True)
            click.echo(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            result = decoder.decode(image_path)
            click.echo(result)
    except Exception as e:
        click.echo(f"❌ Error: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--ssid', required=True, help='WiFi network name')
@click.option('--password', required=True, help='WiFi password')
@click.option('--security', type=click.Choice(['WPA', 'WEP', 'nopass']), default='WPA',
              help='Security type (default: WPA)')
@click.option('--hidden', is_flag=True, help='Network is hidden')
@click.option('-o', '--output', type=click.Path(), help='Output file path')
@click.option('-s', '--size', default=10, help='Box size (default: 10)')
@click.option('-b', '--border', default=4, help='Border size (default: 4)')
def wifi(ssid: str, password: str, security: str, hidden: bool, 
         output: Optional[str], size: int, border: int):
    """
    Generate a WiFi configuration QR code.
    """
    generator = QRGenerator(box_size=size, border=border)
    qr_image = generator.generate_wifi(ssid, password, security, hidden)
    
    if output:
        qr_image.save(output)
        click.echo(f"✅ WiFi QR code saved to: {output}")
    else:
        click.echo("✅ WiFi QR code generated (use -o to save)")


@cli.command()
@click.option('--name', required=True, help='Full name')
@click.option('--phone', help='Phone number')
@click.option('--email', help='Email address')
@click.option('--org', help='Organization')
@click.option('--url', help='Website URL')
@click.option('-o', '--output', type=click.Path(), help='Output file path')
@click.option('-s', '--size', default=10, help='Box size (default: 10)')
@click.option('-b', '--border', default=4, help='Border size (default: 4)')
def vcard(name: str, phone: Optional[str], email: Optional[str], 
          org: Optional[str], url: Optional[str], output: Optional[str],
          size: int, border: int):
    """
    Generate a vCard contact QR code.
    """
    generator = QRGenerator(box_size=size, border=border)
    qr_image = generator.generate_vcard(name, phone, email, org, url)
    
    if output:
        qr_image.save(output)
        click.echo(f"✅ vCard QR code saved to: {output}")
    else:
        click.echo("✅ vCard QR code generated (use -o to save)")


@cli.command()
@click.option('--to', 'to_email', required=True, help='Recipient email address')
@click.option('--subject', help='Email subject')
@click.option('--body', help='Email body')
@click.option('-o', '--output', type=click.Path(), help='Output file path')
def email(to_email: str, subject: Optional[str], body: Optional[str], 
          output: Optional[str]):
    """
    Generate an email QR code.
    """
    generator = QRGenerator()
    qr_image = generator.generate_email(to_email, subject, body)
    
    if output:
        qr_image.save(output)
        click.echo(f"✅ Email QR code saved to: {output}")
    else:
        click.echo("✅ Email QR code generated (use -o to save)")


@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('--gradient', nargs=2, help='Apply gradient colors')
@click.option('--logo', type=click.Path(exists=True), help='Logo to embed')
@click.option('--style', type=click.Choice(['square', 'rounded', 'circle']), default='square',
              help='Module style')
@click.option('-o', '--output', type=click.Path(), required=True, help='Output file path')
def beautify(input_path: str, gradient: Optional[tuple], logo: Optional[str],
             style: str, output: str):
    """
    Beautify an existing QR code image.
    
    INPUT_PATH: Path to the QR code image to beautify.
    """
    from PIL import Image
    
    qr_image = Image.open(input_path)
    beautifier = QRBeautifier()
    
    if style == 'rounded':
        qr_image = beautifier.apply_rounded_modules(qr_image)
    elif style == 'circle':
        qr_image = beautifier.apply_circle_modules(qr_image)
    
    if gradient:
        qr_image = beautifier.apply_gradient(qr_image, gradient[0], gradient[1])
    
    if logo:
        qr_image = beautifier.embed_logo(qr_image, logo)
    
    qr_image.save(output)
    click.echo(f"✅ Beautified QR code saved to: {output}")


@cli.command()
@click.argument('data_file', type=click.File('r'))
@click.option('-o', '--output-dir', type=click.Path(), required=True, 
              help='Output directory for generated QR codes')
@click.option('-p', '--prefix', default='qr', help='Filename prefix (default: qr)')
@click.option('-s', '--size', default=10, help='Box size (default: 10)')
def batch(data_file, output_dir: str, prefix: str, size: int):
    """
    Generate QR codes in batch from a file.
    
    DATA_FILE: File containing one data item per line.
    """
    data_list = [line.strip() for line in data_file if line.strip()]
    
    generator = QRGenerator(box_size=size)
    files = generator.generate_batch(data_list, output_dir, prefix)
    
    click.echo(f"✅ Generated {len(files)} QR codes in: {output_dir}")


def main():
    """Main entry point for CLI."""
    cli()


if __name__ == '__main__':
    main()
