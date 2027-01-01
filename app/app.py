
import streamlit as st
from PIL import Image, ImageOps
from pathlib import Path
import sys
import tempfile
import os


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Lifafa",
    page_icon="🌱",
    layout="wide"
)


# ---------------- PROJECT PATH ----------------

APP_DIR = Path(__file__).resolve().parent

# Supports app.py inside app/ or project root
PROJECT_ROOT = (
    APP_DIR.parent
    if (APP_DIR.parent / "src" / "predict.py").exists()
    else APP_DIR
)

SRC_DIR = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_DIR))


# ---------------- IMPORT TRAINED MODEL ----------------

try:
    from predict import predict_disease
    MODEL_ERROR = None

except Exception as e:
    predict_disease = None
    MODEL_ERROR = str(e)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.block-container {
    max-width: 1040px;
    padding-top: 3.5rem;
}

.hero {
    background: #1F4A2A;
    padding: 28px 32px;
    border-radius: 14px;
    margin-bottom: 24px;
}

.hero h1 {
    color: #fff;
    margin: 0;
    padding: 0;
}

.hero p {
    color: #DCE8D6;
    margin: 8px 0 0;
}

[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed #7A9B6E;
    padding: 28px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🌱 Lifafa</h1>
    <p>Upload a crop leaf photo to check it for disease.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- PREDICTION FUNCTION ----------------

def predict(image):

    if predict_disease is None:
        raise RuntimeError(
            f"Model could not be loaded: {MODEL_ERROR}"
        )

    temp_path = None

    try:

        # Save PIL image temporarily
        with tempfile.NamedTemporaryFile(
            suffix=".jpg",
            delete=False
        ) as temp_file:

            temp_path = temp_file.name

            image.save(
                temp_path,
                format="JPEG"
            )

        # Call trained model
        label, confidence = predict_disease(temp_path)

        # predict_disease returns confidence in percentage (0-100)
        confidence = float(confidence) / 100.0

        return label, confidence

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# ---------------- LABEL FORMATTING ----------------

def format_prediction(label):

    if "___" in label:

        crop, disease = label.split("___", 1)

    else:

        crop = "Unknown Crop"
        disease = label

    crop = crop.replace("_", " ").strip().title()
    disease = disease.replace("_", " ").strip().title()

    return crop, disease


# ---------------- MAIN LAYOUT ----------------

left, right = st.columns(
    [1.1, 1],
    gap="large"
)


# ---------------- LEFT SECTION ----------------

with left:

    st.subheader("Leaf Photo")

    source = st.radio(
        "Photo source",
        ["Upload", "Camera"],
        horizontal=True
    )

    if source == "Upload":

        file = st.file_uploader(
            "Choose a JPG or PNG file",
            type=["jpg", "jpeg", "png"]
        )

    else:

        file = st.camera_input(
            "Take a photo of the leaf"
        )

    image = None

    if file:

        try:

            image = ImageOps.exif_transpose(
                Image.open(file)
            ).convert("RGB")

            st.image(
                image,
                caption="Uploaded leaf image",
                use_container_width=True
            )

        except (OSError, ValueError):

            st.error(
                "This photo couldn't be opened. "
                "Choose another JPG or PNG file."
            )


# ---------------- RIGHT SECTION ----------------

with right:

    st.subheader("Prediction Result")

    if image is None:

        with st.container(border=True):

            st.markdown("### 🌿 For a good photo")

            st.markdown("""
            - Capture a single leaf, up close.
            - Use daylight, without flash.
            - Keep the spotted area in sharp focus.
            - Use a plain background.
            """)

    else:

        with st.spinner("Analyzing your leaf image..."):

            try:

                label, score = predict(image)

                crop, disease = format_prediction(label)

                prediction_error = None

            except Exception as e:

                prediction_error = str(e)

        if prediction_error:

            st.error(
                f"Prediction failed: {prediction_error}"
            )

        else:

            # PREDICTION RESULT

            with st.container(border=True):

                st.success("Prediction generated")

                st.markdown("### 🌾 Crop")
                st.markdown(f"**{crop}**")

                st.markdown("### 🔬 Predicted Disease")
                st.markdown(f"**{disease}**")

                st.divider()

                st.markdown("### Model Confidence")

                st.progress(
                    min(max(score, 0.0), 1.0),
                    text=f"{score:.2%}"
                )

                if score < 0.60:

                    st.warning(
                        "Low confidence! The model is uncertain. "
                        "Try uploading a clearer leaf image."
                    )

                elif score < 0.80:

                    st.info(
                        "Moderate confidence. Verify the result "
                        "before taking any action."
                    )

                else:

                    st.success(
                        "The model has relatively high confidence."
                    )

    st.caption(
        "This AI prediction is an estimate, not a confirmed diagnosis. "
        "Consult an agriculture expert before applying treatment."
    )


# ---------------- MODEL STATUS ----------------

if predict_disease is None:

    st.sidebar.error("Model not loaded")

    st.sidebar.caption(MODEL_ERROR)

else:

    st.sidebar.success("Model connected successfully")

    st.sidebar.caption("MobileNetV2")
