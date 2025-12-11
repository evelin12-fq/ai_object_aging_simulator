from PIL import Image
import numpy as np

def segment_materials(image: Image.Image):
    """
    Dummy material segmentation function.
    In a real implementation, this function should detect different materials
    (plastic, metal, leather, wood, etc.) and return a mask or labeled array.

    Args:
        image (PIL.Image): Input object image.

    Returns:
        np.ndarray: Dummy material mask (same size as image)
    """
    width, height = image.size
    # For now, return a dummy mask of zeros (everything same material)
    material_mask = np.zeros((height, width), dtype=np.uint8)
    return material_mask
