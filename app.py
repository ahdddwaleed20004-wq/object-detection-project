import streamlit as st
import os
from dp import detect

st.set_page_config(page_title="Object Detection")

st.title("Object Detection using YOLOv8")

image = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

if image is not None:

    if not os.path.exists("uploads"):
        os.makedirs("uploads")

    image_path = os.path.join("uploads", image.name)

    with open(image_path, "wb") as f:
        f.write(image.getbuffer())

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image)

    if st.button("Detect"):

        result_image, counts = detect(image_path)

        with col2:
            st.subheader("Detected Image")
            st.image(result_image)

        st.subheader("Detection Results")

        if len(counts) == 0:
            st.write("No objects detected")

        else:
            for name, number in counts.items():
                st.write(f"**{name} : {number}**")