"""
QR Code Beautifier Module
=========================

Provides QR code beautification features including
gradient colors, logo embedding, and custom styling.
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from pathlib import Path
from typing import Optional, Union, Tuple, List
import numpy as np
from io import BytesIO


class QRBeautifier:
    """
    Professional QR Code Beautifier with advanced styling options.
    
    Features:
    - Gradient color QR codes
    - Logo embedding with background
    - Custom shape modules (rounded, dots, etc.)
    - Frame and border styling
    - Background image support
    
    Example:
        >>> beautifier = QRBeautifier()
        >>> qr_image = generator.generate("https://example.com")
        >>> styled = beautifier.apply_gradient(qr_image, "#FF0000", "#0000FF")
    """
    
    MODULE_SHAPES = ['square', 'rounded', 'circle', 'diamond']
    
    def __init__(self):
        """Initialize QR Beautifier."""
        pass
    
    def apply_gradient(
        self,
        qr_image: Image.Image,
        start_color: str,
        end_color: str,
        direction: str = 'horizontal'
    ) -> Image.Image:
        """
        Apply gradient color to QR code.
        
        Args:
            qr_image: PIL Image of QR code
            start_color: Start color (hex or name)
            end_color: End color (hex or name)
            direction: Gradient direction ('horizontal', 'vertical', 'diagonal')
            
        Returns:
            Gradient-colored QR code image
        """
        # Convert to RGBA
        if qr_image.mode != 'RGBA':
            qr_image = qr_image.convert('RGBA')
        
        width, height = qr_image.size
        pixels = qr_image.load()
        
        # Parse colors
        start_rgb = self._parse_color(start_color)
        end_rgb = self._parse_color(end_color)
        
        for y in range(height):
            for x in range(width):
                r, g, b, a = pixels[x, y]
                
                # Only modify black pixels (QR modules)
                if r == 0 and g == 0 and b == 0:
                    # Calculate gradient position
                    if direction == 'horizontal':
                        ratio = x / width
                    elif direction == 'vertical':
                        ratio = y / height
                    else:  # diagonal
                        ratio = (x + y) / (width + height)
                    
                    # Interpolate color
                    new_r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * ratio)
                    new_g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * ratio)
                    new_b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * ratio)
                    
                    pixels[x, y] = (new_r, new_g, new_b, a)
        
        return qr_image
    
    def embed_logo(
        self,
        qr_image: Image.Image,
        logo_path: Union[str, Path],
        size_ratio: float = 0.2,
        border: int = 2,
        border_color: str = "white",
        border_radius: int = 10,
        background_color: Optional[str] = "white"
    ) -> Image.Image:
        """
        Embed a logo in the center of the QR code.
        
        Args:
            qr_image: PIL Image of QR code
            logo_path: Path to logo image
            size_ratio: Logo size as ratio of QR code (0.1-0.3 recommended)
            border: Border width around logo
            border_color: Border color
            border_radius: Corner radius for logo background
            background_color: Background color behind logo
            
        Returns:
            QR code with embedded logo
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        # Load and resize logo
        logo = Image.open(logo_path).convert('RGBA')
        logo_size = int(min(width, height) * size_ratio)
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        
        # Create background for logo
        bg_size = logo_size + border * 2
        background = Image.new('RGBA', (bg_size, bg_size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(background)
        
        # Draw rounded rectangle background
        if background_color:
            draw.rounded_rectangle(
                [0, 0, bg_size - 1, bg_size - 1],
                radius=border_radius,
                fill=self._parse_color(background_color) + (255,)
            )
        
        # Paste logo onto background
        background.paste(logo, (border, border), logo)
        
        # Calculate position (center)
        pos_x = (width - bg_size) // 2
        pos_y = (height - bg_size) // 2
        
        # Paste onto QR code
        qr_image.paste(background, (pos_x, pos_y), background)
        
        return qr_image
    
    def apply_rounded_modules(
        self,
        qr_image: Image.Image,
        radius_ratio: float = 0.5
    ) -> Image.Image:
        """
        Apply rounded corners to QR code modules.
        
        Args:
            qr_image: PIL Image of QR code
            radius_ratio: Corner radius ratio (0-1)
            
        Returns:
            QR code with rounded modules
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        # Create a mask for rounded corners
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        # Find module size (assuming square modules)
        pixels = qr_image.load()
        module_size = self._detect_module_size(qr_image)
        
        if module_size is None:
            return qr_image
        
        radius = int(module_size * radius_ratio / 2)
        
        # Draw rounded squares for each black module
        for y in range(0, height, module_size):
            for x in range(0, width, module_size):
                # Check if this is a black module
                if self._is_black_module(pixels, x, y, module_size):
                    draw.rounded_rectangle(
                        [x, y, x + module_size - 1, y + module_size - 1],
                        radius=radius,
                        fill=255
                    )
        
        # Apply mask
        result = Image.new('RGBA', (width, height), (255, 255, 255, 255))
        result.paste(qr_image, mask=mask)
        
        return result
    
    def apply_circle_modules(
        self,
        qr_image: Image.Image
    ) -> Image.Image:
        """
        Apply circular modules to QR code.
        
        Args:
            qr_image: PIL Image of QR code
            
        Returns:
            QR code with circular modules
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        result = Image.new('RGBA', (width, height), (255, 255, 255, 255))
        draw = ImageDraw.Draw(result)
        
        pixels = qr_image.load()
        module_size = self._detect_module_size(qr_image)
        
        if module_size is None:
            return qr_image
        
        # Get the color of black modules
        module_color = self._get_module_color(pixels, width, height)
        
        # Draw circles for each black module
        for y in range(0, height, module_size):
            for x in range(0, width, module_size):
                if self._is_black_module(pixels, x, y, module_size):
                    draw.ellipse(
                        [x, y, x + module_size - 1, y + module_size - 1],
                        fill=module_color
                    )
        
        return result
    
    def add_frame(
        self,
        qr_image: Image.Image,
        frame_width: int = 20,
        frame_color: str = "white",
        border_width: int = 2,
        border_color: str = "black"
    ) -> Image.Image:
        """
        Add a decorative frame around the QR code.
        
        Args:
            qr_image: PIL Image of QR code
            frame_width: Width of the frame
            frame_color: Frame background color
            border_width: Border line width
            border_color: Border line color
            
        Returns:
            Framed QR code image
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        new_width = width + frame_width * 2
        new_height = height + frame_width * 2
        
        # Create frame
        frame = Image.new('RGBA', (new_width, new_height), self._parse_color(frame_color) + (255,))
        
        # Draw border
        draw = ImageDraw.Draw(frame)
        draw.rectangle(
            [border_width - 1, border_width - 1, new_width - border_width, new_height - border_width],
            outline=self._parse_color(border_color) + (255,),
            width=border_width
        )
        
        # Paste QR code
        frame.paste(qr_image, (frame_width, frame_width), qr_image)
        
        return frame
    
    def set_background_image(
        self,
        qr_image: Image.Image,
        background_path: Union[str, Path],
        opacity: float = 0.3
    ) -> Image.Image:
        """
        Set a background image behind the QR code.
        
        Args:
            qr_image: PIL Image of QR code
            background_path: Path to background image
            opacity: Background opacity (0-1)
            
        Returns:
            QR code with background image
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        # Load and resize background
        bg = Image.open(background_path).convert('RGBA')
        bg = bg.resize((width, height), Image.Resampling.LANCZOS)
        
        # Apply opacity to background
        if opacity < 1:
            bg = Image.blend(Image.new('RGBA', (width, height), (255, 255, 255, 255)), bg, opacity)
        
        # Composite: background where QR is white, QR where QR is not white
        result = Image.new('RGBA', (width, height))
        pixels_qr = qr_image.load()
        pixels_bg = bg.load()
        pixels_result = result.load()
        
        for y in range(height):
            for x in range(width):
                r, g, b, a = pixels_qr[x, y]
                # If pixel is white (background), use background image
                if r > 200 and g > 200 and b > 200:
                    pixels_result[x, y] = pixels_bg[x, y]
                else:
                    pixels_result[x, y] = pixels_qr[x, y]
        
        return result
    
    def add_text(
        self,
        qr_image: Image.Image,
        text: str,
        position: str = 'bottom',
        font_size: int = 20,
        text_color: str = "black",
        padding: int = 10
    ) -> Image.Image:
        """
        Add text label to QR code.
        
        Args:
            qr_image: PIL Image of QR code
            text: Text to add
            position: Position ('top', 'bottom')
            font_size: Font size in pixels
            text_color: Text color
            padding: Padding around text
            
        Returns:
            QR code with text label
        """
        qr_image = qr_image.convert('RGBA')
        width, height = qr_image.size
        
        # Calculate new dimensions
        try:
            from PIL import ImageFont
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
        except Exception:
            font = ImageFont.load_default()
        
        # Get text size
        temp_draw = ImageDraw.Draw(qr_image)
        bbox = temp_draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        new_height = height + text_height + padding * 2
        result = Image.new('RGBA', (max(width, text_width + padding * 2), new_height), (255, 255, 255, 255))
        
        # Paste QR code
        if position == 'bottom':
            result.paste(qr_image, ((result.width - width) // 2, 0))
            text_y = height + padding
        else:  # top
            result.paste(qr_image, ((result.width - width) // 2, text_height + padding * 2))
            text_y = padding
        
        # Draw text
        draw = ImageDraw.Draw(result)
        text_x = (result.width - text_width) // 2
        draw.text((text_x, text_y), text, fill=self._parse_color(text_color) + (255,), font=font)
        
        return result
    
    def apply_style_preset(
        self,
        qr_image: Image.Image,
        preset: str = 'default'
    ) -> Image.Image:
        """
        Apply a predefined style preset.
        
        Args:
            qr_image: PIL Image of QR code
            preset: Preset name ('default', 'modern', 'elegant', 'playful')
            
        Returns:
            Styled QR code image
        """
        presets = {
            'default': {},
            'modern': {
                'gradient': ('#2196F3', '#1976D2'),
                'modules': 'rounded'
            },
            'elegant': {
                'gradient': ('#424242', '#757575'),
                'modules': 'rounded'
            },
            'playful': {
                'modules': 'circle'
            }
        }
        
        config = presets.get(preset, {})
        result = qr_image
        
        if 'gradient' in config:
            result = self.apply_gradient(result, config['gradient'][0], config['gradient'][1])
        
        if config.get('modules') == 'rounded':
            result = self.apply_rounded_modules(result)
        elif config.get('modules') == 'circle':
            result = self.apply_circle_modules(result)
        
        return result
    
    # Helper methods
    def _parse_color(self, color: str) -> Tuple[int, int, int]:
        """Parse color string to RGB tuple."""
        if color.startswith('#'):
            color = color.lstrip('#')
            return tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        else:
            from PIL import ImageColor
            return ImageColor.getrgb(color)[:3]
    
    def _detect_module_size(self, image: Image.Image) -> Optional[int]:
        """Detect the size of QR code modules."""
        pixels = image.load()
        width, height = image.size
        
        # Scan from top-left to find first black pixel
        for y in range(height):
            for x in range(width):
                r, g, b, a = pixels[x, y]
                if r < 128 and g < 128 and b < 128:
                    # Found a black pixel, measure the run
                    run = 0
                    for xx in range(x, min(x + 50, width)):
                        r, g, b, a = pixels[xx, y]
                        if r < 128 and g < 128 and b < 128:
                            run += 1
                        else:
                            break
                    return run if run > 0 else None
        
        return None
    
    def _is_black_module(self, pixels, x: int, y: int, module_size: int) -> bool:
        """Check if the module at position is black."""
        # Check center of module
        cx = min(x + module_size // 2, pixels.size[0] - 1)
        cy = min(y + module_size // 2, pixels.size[1] - 1)
        r, g, b, a = pixels[cx, cy]
        return r < 128 and g < 128 and b < 128
    
    def _get_module_color(self, pixels, width: int, height: int) -> Tuple[int, int, int, int]:
        """Get the color of black modules."""
        for y in range(height):
            for x in range(width):
                r, g, b, a = pixels[x, y]
                if r < 128 and g < 128 and b < 128:
                    return (r, g, b, a)
        return (0, 0, 0, 255)
