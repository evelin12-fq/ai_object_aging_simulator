import streamlit as st
from PIL import Image
import io

# Import helper modules
from utils.helpers import load_image, image_to_bytes, resize_image
from models.material_segment import segment_materials
from models.aging_generator import generate_aged_version

st.set_page_config(page_title="AI Object Aging Simulator", layout="wide")

st.title("🧪 AI Object Aging Simulator")
st.write("Upload an object image and preview how it may look after 1, 3, and 10 years.")

# ----------------------------
# UNIVERSAL IMAGE UPLOADER
# ----------------------------
uploaded_file = st.file_uploader(
    "Upload your object image",
    type=None  # Allows all file types
)

# --------------------------------------------
# MAIN WORKFLOW
# --------------------------------------------
if uploaded_file:
    image = load_image(uploaded_file)

    if image:
        # Optional: resize large images for faster processing
        image = resize_image(image, max_size=1024)
        st.image(image, caption="Original Image", use_container_width=True)
        st.markdown("---")

        if st.button("Generate Aging Simulation", type="primary"):
            with st.spinner("Simulating future aging..."):
                # ----------------------------
                # Material Segmentation
                # ----------------------------
                material_mask = segment_materials(image)

                # ----------------------------
                # Aging Generation
                # ----------------------------
                aged_1 = generate_aged_version(image, material_mask, years=1)
                aged_3 = generate_aged_version(image, material_mask, years=3)
                aged_10 = generate_aged_version(image, material_mask, years=10)

            # ----------------------------
            # Display Columns
            # ----------------------------
            col1, col2, col3 = st.columns(3)

            col1.header("1 Year")
            col1.image(aged_1, use_container_width=True)

            col2.header("3 Years")
            col2.image(aged_3, use_container_width=True)

            col3.header("10 Years")
            col3.image(aged_10, use_container_width=True)

            st.markdown("---")

            # ----------------------------
            # DOWNLOAD BUTTONS
            # ----------------------------
            st.subheader("Download Results")
            download_cols = st.columns(3)

            download_cols[0].download_button(
                "Download 1-Year Image",
                data=image_to_bytes(aged_1),
                file_name="aged_1_year.png",
                mime="image/png"
            )
            download_cols[1].download_button(
                "Download 3-Year Image",
                data=image_to_bytes(aged_3),
                file_name="aged_3_years.png",
                mime="image/png"
            )
            download_cols[2].download_button(
                "Download 10-Year Image",
                data=image_to_bytes(aged_10),
                file_name="aged_10_years.png",
                mime="image/png"
            )
