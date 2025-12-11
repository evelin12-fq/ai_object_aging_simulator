# Aging presets for different materials
# This will guide the aging generator in the future AI implementation

aging_presets = {
    "plastic": {
        "1": {"color": 0.9, "blur": 0.8},
        "3": {"color": 0.6, "detail": True},
        "10": {"color": 0.3, "sharpness": 0.5, "smooth_more": True},
    },
    "metal": {
        "1": {"color": 0.95, "blur": 0.5},
        "3": {"color": 0.7, "detail": True},
        "10": {"color": 0.4, "sharpness": 0.6, "smooth_more": True},
    },
    "leather": {
        "1": {"color": 0.9, "blur": 0.5},
        "3": {"color": 0.65, "detail": True},
        "10": {"color": 0.35, "sharpness": 0.5, "smooth_more": True},
    },
    "wood": {
        "1": {"color": 0.92, "blur": 0.5},
        "3": {"color": 0.7, "detail": True},
        "10": {"color": 0.4, "sharpness": 0.5, "smooth_more": True},
    }
}

def get_preset(material: str, years: int):
    """
    Get aging preset for a material and timeline
    Args:
        material: material name (plastic, metal, leather, wood)
        years: 1, 3, or 10
    Returns:
        dict: preset dictionary
    """
    return aging_presets.get(material, {}).get(str(years), {})
