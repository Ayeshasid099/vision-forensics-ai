# utils/image_preprocess.py
from PIL import Image
import os

def validate_and_prepare(image_path, max_size=1600):
    """
    Validate the image and downscale if too large.
    Returns the image_path (could overwrite original file).
    """
    try:
        img = Image.open(image_path)
        img.verify()
    except Exception as e:
        raise ValueError("Invalid image file") from e

    img = Image.open(image_path)
    w, h = img.size
    if max(w, h) > max_size:
        scale = max_size / float(max(w, h))
        new_w, new_h = int(w*scale), int(h*scale)
        img = img.resize((new_w, new_h), Image.LANCZOS)
        img.save(image_path, format="JPEG", quality=85)
    return image_path