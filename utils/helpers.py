from PIL import Image
import io

def load_image(file):
    """
    Load an image file and convert to RGB.
    Args:
        file: Uploaded file (Streamlit or local)
    Returns:
        PIL.Image or None
    """
    try:
        img = Image.open(file).convert("RGB")
        return img
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

def image_to_bytes(img, format="PNG"):
    """
    Convert PIL.Image to bytes for downloading
    Args:
        img: PIL.Image object
        format: Image format
    Returns:
        bytes
    """
    buf = io.BytesIO()
    img.save(buf, format=format)
    return buf.getvalue()

def resize_image(img, max_size=1024):
    """
    Resize image maintaining aspect ratio
    Args:
        img: PIL.Image object
        max_size: maximum width/height
    Returns:
        PIL.Image
    """
    img.thumbnail((max_size, max_size))
    return img
