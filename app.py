
# Import Libraries
import streamlit as st
import numpy as np
import cv2
import io
from PIL import Image
from detector import process_image

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Object Size Detector",
    page_icon="📏",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("📏 Object Size Detector")
st.caption("Measure the Width, Height and Area of an object using an A4 sheet.")

st.divider()

# -----------------------------
# Upload Image
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

# -----------------------------
# Process Image
# -----------------------------
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Selected Image",
        use_container_width=True
    )

    if st.button("Measure Object", use_container_width=True):

        image_np = np.array(image.convert("RGB"))
        image_cv = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)

        with st.spinner("Processing Image..."):
            result, error = process_image(image_cv)

        if error:
            st.error(error)

        else:

            st.success("✅ Measurement Completed Successfully!")

            result_rgb = cv2.cvtColor(
                result["image"],
                cv2.COLOR_BGR2RGB
            )

            st.image(
                result_rgb,
                caption="Measurement Result",
                use_container_width=True
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Width",
                f"{result['width']} cm"
            )

            col2.metric(
                "Height",
                f"{result['height']} cm"
            )

            col3.metric(
                "Area",
                f"{result['area']} cm²"
            )

            # -----------------------------
            # Download Without Saving File
            # -----------------------------


            result_image = Image.fromarray(result_rgb)

            buffer = io.BytesIO()
            result_image.save(buffer, format="JPEG")

            st.download_button(
                label="📥 Download Result",
                data=buffer.getvalue(),
                file_name="result.jpg",
                mime="image/jpeg",
                use_container_width=True
            )

