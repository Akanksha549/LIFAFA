import os
import sys
import tempfile

import streamlit as st

SRC_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "src")
)
sys.path.append(SRC_DIR)

from predict import predict_disease


st.set_page_config(
    page_title="Lifafa | Crop Disease AI",
    page_icon="🌱",
    layout="centered",
)

st.title("🌱 Lifafa")
st.subheader("AI-Powered Crop Disease Detection")
st.write("Upload a crop leaf image to get a model prediction.")

uploaded_file = st.file_uploader(
    "Upload crop image",
    type=["jpg", "jpeg", "png"],
)

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded crop image", use_container_width=True)

    if st.button("Predict disease"):
        suffix = os.path.splitext(uploaded_file.name)[1] or ".jpg"
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=suffix
            ) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.spinner("Analyzing image..."):
                disease, score = predict_disease(temp_path)

            st.success("Prediction generated")
            st.subheader("Predicted class")
            st.write(disease)
            st.subheader("Model score")
            st.progress(min(max(int(score), 0), 100))
            st.write(f"{score:.2f}%")
            st.caption(
                "The model score is not a confirmed diagnosis. "
                "Use expert/local agricultural guidance before taking action."
            )

        except Exception as error:
            st.error(f"Could not process this image: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
