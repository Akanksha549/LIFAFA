import json
import os

import numpy as np
from tensorflow.keras.models import load_model

from preprocessing import preprocess_image


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "lifafa_model.keras")
CLASS_PATH = os.path.join(BASE_DIR, "models", "class_names.json")

model = load_model(MODEL_PATH)

with open(CLASS_PATH, "r", encoding="utf-8") as file:
    class_names = json.load(file)


def predict_disease(image_path):
    image = preprocess_image(image_path)
    predictions = model.predict(image, verbose=0)
    index = int(np.argmax(predictions[0]))
    disease = class_names[index]
    score = float(predictions[0][index]) * 100
    return disease, score


if __name__ == "__main__":
    image_path = input("Enter crop image path: ").strip()

    if os.path.isfile(image_path):
        disease, score = predict_disease(image_path)
        print("\nLIFAFA PREDICTION")
        print("Predicted class:", disease)
        print("Model score:", round(score, 2), "%")
        print("Note: This score is not a guarantee of diagnosis.")
    else:
        print("Image not found. Please check the path.")
