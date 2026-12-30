import numpy as np
from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input


IMG_SIZE = 224


def preprocess_image(image_path, image_size=IMG_SIZE):
    """
    Load an image as RGB, resize it to the training size, and apply
    MobileNetV2 preprocessing (the same preprocessing used in Colab).
    """
    image = Image.open(image_path).convert("RGB")
    image = image.resize((image_size, image_size))
    image = np.asarray(image, dtype=np.float32)
    image = preprocess_input(image)
    image = np.expand_dims(image, axis=0)
    return image
