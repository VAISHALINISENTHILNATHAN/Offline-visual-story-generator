# app.py
import streamlit as st
from PIL import Image
import matplotlib.pyplot as plt
import os

from generate_story import get_image_captions, generate_story_advanced

st.set_page_config(page_title="Offline Visual Story Generator", layout="wide")
st.title("📖 Offline Visual Story Generator")

# -------------------------------
# Upload Images
# -------------------------------
uploaded_files = st.file_uploader(
    "Upload one or more images", type=["png","jpg","jpeg"], accept_multiple_files=True
)
images = []
if uploaded_files:
    for file in uploaded_files:
        img = Image.open(file).convert("RGB")
        images.append(img)

    st.subheader("Uploaded Images")
    fig, axs = plt.subplots(1, len(images), figsize=(15, 5))
    if len(images) == 1:
        axs = [axs]
    for ax, img in zip(axs, images):
        ax.imshow(img)
        ax.axis("off")
    st.pyplot(fig)

# -------------------------------
# Story Parameters
# -------------------------------
style = st.text_input("Story style", value="adventurous")

# -------------------------------
# Generate Story
# -------------------------------
if st.button("Generate Story") and images:
    st.info("Generating image captions...")
    captions = get_image_captions(images)

    st.subheader("Generated Image Descriptions")
    for i, cap in enumerate(captions, 1):
        st.write(f"**Image {i}:** {cap}")

    st.info("Generating story...")
    story = generate_story_advanced(captions, style=style)

    st.subheader("Generated Story")
    st.write(story)

    # -------------------------------
    # Save story
    # -------------------------------
    os.makedirs("stories", exist_ok=True)
    story_file = os.path.join("stories", "story_output.txt")
    with open(story_file, "a", encoding="utf-8") as f:
        f.write(story + "\n\n")
    st.success(f"Story saved to {story_file}")

    # Download button
    st.download_button(
        label="📥 Download Story",
        data=story,
        file_name="generated_story.txt",
        mime="text/plain"
    )
