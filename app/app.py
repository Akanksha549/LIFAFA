
import streamlit as st
from PIL import Image, ImageOps


st.set_page_config(
    page_title="Lifafa",
    page_icon="🌱",
    layout="wide"
)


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


# ---------------- MODEL PREDICTION ----------------

def predict(image):
    """
    Connect your trained model here.

    Expected output:
    [
        ("Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot", 0.5539),
        ("Corn_(maize)___Common_rust", 0.25),
        ...
    ]

    Probability must be between 0 and 1.
    """

    return None


# ---------------- LABEL FORMATTING ----------------

def format_prediction(label):

    if "___" in label:
        crop, disease = label.split("___", 1)
    else:
        crop = "Unknown crop"
        disease = label

    crop = crop.replace("_", " ").strip().title()
    disease = disease.replace("_", " ").strip().title()

    return crop, disease


# ---------------- MAIN LAYOUT ----------------

left, right = st.columns([1.1, 1], gap="large")


# ---------------- LEFT: IMAGE INPUT ----------------

with left:

    st.subheader("Leaf photo")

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

        file = st.camera_input("Take a photo of the leaf")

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


# ---------------- RIGHT: PREDICTION RESULT ----------------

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
                results = predict(image)

            except Exception as e:
                results = None
                st.error(f"Prediction failed: {e}")

        if results:

            results = sorted(
                results,
                key=lambda x: x[1],
                reverse=True
            )

            label, score = results[0]

            crop, disease = format_prediction(label)

            with st.container(border=True):

                st.success("Prediction generated")

                st.markdown("### 🌾 Crop")
                st.markdown(f"**{crop}**")

                st.markdown("### 🔬 Predicted disease")
                st.markdown(f"**{disease}**")

                st.divider()

                st.markdown("### Model confidence")

                st.progress(
                    min(max(float(score), 0.0), 1.0),
                    text=f"{score:.2%}"
                )

                if score < 0.60:

                    st.warning(
                        "Low confidence! Try uploading a clearer "
                        "leaf image. The prediction may be incorrect."
                    )

                elif score < 0.80:

                    st.info(
                        "Moderate confidence. Verify the result "
                        "before taking action."
                    )

                else:

                    st.success(
                        "The model has relatively high confidence."
                    )

            # OTHER PREDICTIONS

            if len(results) > 1:

                st.markdown("### Other possibilities")

                for name, probability in results[1:3]:

                    _, other_disease = format_prediction(name)

                    st.progress(
                        min(max(float(probability), 0.0), 1.0),
                        text=f"{other_disease}: {probability:.2%}"
                    )

        else:

            st.info(
                "No prediction available. "
                "Please connect your trained model to predict()."
            )

    st.caption(
        "AI-generated estimates are not confirmed diagnoses. "
        "Consult an agriculture expert before applying any treatment."
    )

    
