# 🌱 LIFAFA – AI-Powered Crop Disease Detection

**An AI-based crop disease prediction system designed to help farmers identify plant diseases through leaf images.**

## 📌 Project Overview

LIFAFA is an AI-powered crop disease detection project that uses Deep Learning and Convolutional Neural Networks (CNN) to identify crop diseases from leaf images.

The project currently supports 17 classes across Corn, Potato, and Tomato crops.

## ✨ Key Features

- AI-based crop disease prediction
- Supports 17 crop disease classes
- Image-based disease identification
- Prediction confidence score
- Farmer-friendly interface using Streamlit
- Designed with future multilingual voice support in mind

## 🌾 Supported Crops

- Corn (Maize)
- Potato
- Tomato

## 🧠 Model Performance

| Metric | Result |
|---|---:|
| Test Accuracy | 83.36% |
| Test Loss | 0.5627 |
| Number of Classes | 17 |
| Test Images | 3,623 |

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- CNN
- NumPy
- Pandas
- Scikit-learn
- Streamlit
- Pillow

## 📁 Project Structure

```text
LIFAFA/
├── app/
│   └── app.py
├── data/
├── models/
│   ├── best_model.keras
│   ├── lifafa_model.keras
│   ├── class_names.json
│   └── training_history.json
├── notebooks/
├── reports/
├── src/
│   ├── predict.py
│   └── preprocessing.py
├── .gitignore
├── README.md
└── requirements.txt
```

## 🚀 Project Status

Currently implemented:
- Dataset collection and preprocessing
- CNN model training and fine-tuning
- Model evaluation
- Model and class-name saving
- Prediction pipeline
- Initial Streamlit interface

Future improvements:
- Multilingual voice input and output
- Regional language support
- Improved disease classification
- Farmer-friendly recommendations
- Cloud deployment

## 👩‍💻 Developer

**Akanksha Mishra**

B.Tech – Computer Science

- GitHub: https://github.com/Akanksha549/
- LinkedIn: https://www.linkedin.com/in/akanksha-mishra-7894912bb/

---

*LIFAFA – Making crop disease identification more accessible through AI.* 🌱