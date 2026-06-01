"""
QR Code Decoder Module
======================

Provides QR code decoding capabilities with support for
multiple image formats and batch processing.
"""

import cv2
import numpy as np
from pathlib import Path
from typing import Optional, Union, List, Tuple
from PIL import Image

# Optional import for zxing
try:
    import zxing
    HAS_ZXING = True
except ImportError:
    HAS_ZXING = False


class QRDecoder:
    """
    Professional QR Code Decoder with advanced features.
    
    Features:
    - Decode QR codes from image files
    - Support multiple image formats
    - Batch decoding capability
    - Return decoded data with metadata
    
    Example:
        >>> decoder = QRDecoder()
        >>> result = decoder.decode("qrcode.png")
        >>> print(result.content)
    """
    
    def __init__(self):
        """Initialize QR Decoder."""
        self.reader = None
        if HAS_ZXING:
            try:
                self.reader = zxing.BarCodeReader()
            except Exception:
                pass
    
    def decode(
        self,
        image_path: Union[str, Path],
        return_metadata: bool = False
    ) -> Union[str, dict]:
        """
        Decode a QR code from an image file.
        
        Args:
            image_path: Path to the image file
            return_metadata: Whether to return full metadata
            
        Returns:
            Decoded content string or dict with metadata
        """
        image_path = Path(image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"Image file not found: {image_path}")
        
        # Use OpenCV for detection
        img = cv2.imread(str(image_path))
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        detector = cv2.QRCodeDetector()
        data, bbox, _ = detector.detectAndDecode(img)
        
        if data:
            if return_metadata:
                return {
                    'content': data,
                    'format': 'QR_CODE',
                    'bounding_box': bbox.tolist() if bbox is not None else None,
                    'image_path': str(image_path)
                }
            return data
        
        # Fallback to zxing for more robust detection
        if self.reader:
            try:
                result = self.reader.decode(str(image_path))
                if result:
                    if return_metadata:
                        return {
                            'content': result.parsed,
                            'format': result.format,
                            'bounding_box': None,
                            'image_path': str(image_path)
                        }
                    return result.parsed
            except Exception:
                pass
        
        raise ValueError(f"Could not decode QR code from: {image_path}")
    
    def decode_from_bytes(
        self,
        image_bytes: bytes,
        return_metadata: bool = False
    ) -> Union[str, dict]:
        """
        Decode a QR code from image bytes.
        
        Args:
            image_bytes: Image data as bytes
            return_metadata: Whether to return full metadata
            
        Returns:
            Decoded content string or dict with metadata
        """
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            raise ValueError("Could not decode image bytes")
        
        detector = cv2.QRCodeDetector()
        data, bbox, _ = detector.detectAndDecode(img)
        
        if data:
            if return_metadata:
                return {
                    'content': data,
                    'format': 'QR_CODE',
                    'bounding_box': bbox.tolist() if bbox is not None else None,
                }
            return data
        
        raise ValueError("Could not decode QR code from image bytes")
    
    def decode_from_pil(
        self,
        pil_image: Image.Image,
        return_metadata: bool = False
    ) -> Union[str, dict]:
        """
        Decode a QR code from a PIL Image.
        
        Args:
            pil_image: PIL Image object
            return_metadata: Whether to return full metadata
            
        Returns:
            Decoded content string or dict with metadata
        """
        # Convert PIL to OpenCV format
        img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
        
        detector = cv2.QRCodeDetector()
        data, bbox, _ = detector.detectAndDecode(img)
        
        if data:
            if return_metadata:
                return {
                    'content': data,
                    'format': 'QR_CODE',
                    'bounding_box': bbox.tolist() if bbox is not None else None,
                }
            return data
        
        raise ValueError("Could not decode QR code from PIL image")
    
    def decode_batch(
        self,
        image_paths: List[Union[str, Path]],
        continue_on_error: bool = True
    ) -> List[dict]:
        """
        Decode multiple QR codes in batch.
        
        Args:
            image_paths: List of image file paths
            continue_on_error: Whether to continue if decoding fails
            
        Returns:
            List of decoding results with status
        """
        results = []
        for path in image_paths:
            try:
                result = self.decode(path, return_metadata=True)
                result['status'] = 'success'
                results.append(result)
            except Exception as e:
                if continue_on_error:
                    results.append({
                        'status': 'error',
                        'error': str(e),
                        'image_path': str(path)
                    })
                else:
                    raise
        
        return results
    
    def detect_qr_codes(
        self,
        image_path: Union[str, Path]
    ) -> List[Tuple[str, np.ndarray]]:
        """
        Detect all QR codes in an image and return their positions.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            List of tuples (decoded_content, bounding_box)
        """
        img = cv2.imread(str(image_path))
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        detector = cv2.QRCodeDetector()
        data, points, _ = detector.detectAndDecode(img)
        
        results = []
        if data and points is not None:
            results.append((data, points))
        
        return results
