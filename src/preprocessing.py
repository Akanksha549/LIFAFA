import numpy as np
from PIL import Image


def preprocess_image(image_path, image_size=64):

    # Load image
    image = Image.open(image_path).convert("RGB")

    # Resize image
    image = image.resize((image_size, image_size))

    # Convert into NumPy array
    image = np.array(image, dtype=np.float32)

    # Normalize pixel values
    image = image / 255.0

    # Add batch dimension
    image = np.expand_dims(image, axis=0)

    return image