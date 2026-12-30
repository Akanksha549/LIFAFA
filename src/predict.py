import os
import json
import numpy as np

from tensorflow.keras.models import load_model
from preprocessing import preprocess_image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "lifafa_model.keras")
CLASS_PATH = os.path.join(BASE_DIR, "models", "class_names.json")

# Load model
model = load_model(MODEL_PATH)

# Load class names
with open(CLASS_PATH, "r") as f:
    class_names = json.load(f)


def predict_disease(image_path):

    image = preprocess_image(image_path)

    predictions = model.predict(image, verbose=0)

    index = np.argmax(predictions[0])

    disease = class_names[index]
    confidence = float(predictions[0][index]) * 100

    return disease, confidence


if __name__ == "__main__":

    path = input("Enter crop image path: ")

    if os.path.exists(path):
        disease, confidence = predict_disease(path)

        print("\nLIFAFA PREDICTION")
        print("Disease:", disease)
        print("Confidence:", round(confidence, 2), "%")
    else:
        print("Image not found!")