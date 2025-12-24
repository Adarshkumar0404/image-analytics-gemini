import streamlit as st
from PIL import Image
import gemini_utility as gu  # Importing our separate logic file

# Page Configuration
st.set_page_config(page_title="Image Analytics", page_icon="📸", layout="centered")

st.title("📸 Image Analytics")
st.write("Upload an image and enter a text prompt to analyze it using Gemini AI.")

# File Uploader
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

# Image Display Logic
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
else:
    st.info("Please upload an image to begin.")

# Input Prompt
prompt = st.text_input("Enter your prompt", placeholder="e.g., Describe what is happening in this image")

# Button Action
if st.button("Get Response"):
    if uploaded_file is None:
        st.warning("Please upload an image first.")
    elif not prompt.strip():
        st.warning("Please enter a text prompt.")
    else:
        try:
            with st.spinner("Analyzing image... please wait"):
                # Call the function from our utility file
                result = gu.load_gemini_pro_vision_model(prompt, image)
                
                st.subheader("AI Response")
                st.markdown(result)
        except ValueError as ve:
            st.error(f"Configuration Error: {ve}")
        except Exception as e:
            st.error(f"An error occurred: {e}")