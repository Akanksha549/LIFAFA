# LIFAFA – AI-Powered Crop Disease Detection

Lifafa is an AI-based image classification project that predicts one of 17 crop-leaf classes across corn (maize), potato, and tomato using the PlantVillage dataset.

> **Research/demo project:** The model was evaluated on a held-out PlantVillage test split. It has not been validated on real farm conditions, different cameras, or field images. Predictions are not a substitute for expert agricultural diagnosis.

## Current model and evaluation

- Model backbone: MobileNetV2 pretrained on ImageNet, with a custom classification head.
- Input size: 224 × 224 RGB.
- Preprocessing: TensorFlow/Keras MobileNetV2 `preprocess_input`.
- Classes: 17.
- Cleaned image records: 24,150.
- Split: 16,905 training / 3,622 validation / 3,623 testing.
- Test accuracy: **83.36%**.
- Test loss: **0.5627**.
- Weighted F1-score: **0.84**.
- Macro F1-score: **0.81**.

The per-class results are available in `reports/classification_report.txt`.

## Project structure

```text
LIFAFA/
├── app/
│   └── app.py
├── models/
│   ├── lifafa_model.keras
│   ├── class_names.json
│   └── training_history.json
├── notebooks/
│   └── Lifafa_Training.ipynb
├── reports/
│   └── classification_report.txt
├── src/
│   ├── predict.py
│   └── preprocessing.py
├── .gitignore
├── README.md
└── requirements.txt
```

The dataset itself is not included in this repository because of its size. Follow the notebook's dataset setup steps to obtain it.

## Run the Streamlit app

Use a Python version supported by the TensorFlow release selected for deployment.

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

## Important preprocessing consistency

Training and inference must use the same image size and preprocessing. This project uses 224 × 224 images and MobileNetV2 `preprocess_input` in both paths.

## Current status

- PlantVillage dataset collection and cleaning
- 17-class dataset preparation and stratified train/validation/test split
- MobileNetV2 transfer-learning model training
- Test-set evaluation and classification report
- Saved model and class-name mapping
- Python prediction pipeline
- Initial Streamlit interface

## Future improvements

- Validate with real field images from different regions and devices
- Improve weaker classes using more representative data
- Add regional-language voice input/output
- Add carefully sourced disease information and farmer guidance
- Deploy after testing the cloud runtime and model-loading process

## Author

Akanksha Mishra

- GitHub: https://github.com/Akanksha549/
- LinkedIn: https://www.linkedin.com/in/akanksha-mishra-7894912bb/
- Live App Link:  https://lifafa-ai.streamlit.app/
