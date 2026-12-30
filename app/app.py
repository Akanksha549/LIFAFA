import streamlit as st
import sys
import os

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
)

from predict import predict_disease

st.set_page_config(
    page_title="Lifafa | Crop Disease AI",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Lifafa")
st.subheader("AI-Powered Crop Disease Detection")

st.write(
    "Upload a crop leaf image to identify possible diseases."
)

uploaded_file = st.file_uploader(
    "Upload Crop Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    st.image(uploaded_file, caption="Uploaded Crop Image")

    if st.button("Predict Disease"):

        with st.spinner("Analyzing crop image..."):

            import tempfile

            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".jpg"
            ) as temp:
                temp.write(uploaded_file.getvalue())
                image_path = temp.name

            disease, confidence = predict_disease(image_path)

            st.success("Prediction Complete!")
            st.write("### Predicted Disease")
            st.write(disease)

            st.write("### Prediction Score")
            st.progress(min(int(confidence), 100))
            st.write(f"{confidence:.2f}%")

            os.remove(image_path)