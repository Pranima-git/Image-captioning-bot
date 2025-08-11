import os
from dotenv import load_dotenv
import streamlit as st
import google.generativeai as genai
from PIL import Image

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Streamlit App
st.title("Gemini Image Captioning Bot")

# Dropdown to choose model
model_choice = st.selectbox(
    "Choose Gemini model:",
    ["gemini-1.5-pro", "gemini-2.0-flash-exp"]
)

# File uploader
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

# Process when file is uploaded
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Generate Caption"):
        with st.spinner("Thinking..."):
            try:
                model = genai.GenerativeModel(model_choice)
                response = model.generate_content([
                    "Write a descriptive caption for this image:",
                    image
                ])
                st.success("✅ Caption generated!")
                st.write("📌 **Caption:**", response.text)
            except Exception as e:
                st.error(f"❌ Error: {e}")
