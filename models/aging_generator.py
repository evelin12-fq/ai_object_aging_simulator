from PIL import Image, ImageEnhance, ImageFilter

def generate_aged_version(image: Image.Image, material_mask=None, years=1):
    """
    Dummy aging generator function.
    Apply mock aging effect depending on the number of years.

    Args:
        image (PIL.Image): Input object image.
        material_mask (np.ndarray, optional): Material segmentation mask. Defaults to None.
        years (int): Aging years (1, 3, 10)

    Returns:
        PIL.Image: Aged image
    """
    aged = image.copy()

    if years == 1:
        aged = aged.filter(ImageFilter.GaussianBlur(0.8))
        aged = ImageEnhance.Color(aged).enhance(0.9)
    elif years == 3:
        aged = ImageEnhance.Color(aged).enhance(0.6)
        aged = aged.filter(ImageFilter.DETAIL)
    elif years == 10:
        aged = ImageEnhance.Color(aged).enhance(0.3)
        aged = ImageEnhance.Sharpness(aged).enhance(0.5)
        aged = aged.filter(ImageFilter.SMOOTH_MORE)
    else:
        # If unknown year, return original
        pass

    return aged
