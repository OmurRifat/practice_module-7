import streamlit as st
import re
from PIL import Image
from practice_api_calling import code_error_explainer, audio_transcription

# Page config
st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="wide")

# Title and description
st.title("AI Assistant")
st.write("Welcome to the AI Assistant! This will help you to debug your errors.")
st.divider()

# Sidebar for image upload
with st.sidebar:
    st.header("Upload an Image")
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", width=250)
    # Input prompt
    input_prompt = st.text_area("Enter your prompt for the AI", placeholder="Describe the error or issue you want to debug...")
    # Get response btn
    pressed= st.button("Click the button to initiate AI",type="primary")

if pressed:
    if uploaded_file is None:
        st.error("Please upload an image to proceed.")
    else:
        with st.spinner("Analyzing the image..."):
            api_response = code_error_explainer(image, input_prompt)
            st.warning("Please have a note that, for token limit issue, the response is generate within 100 words. So, the explanation is not detailed as it should be.")
            st.markdown("### AI Explanation and Solution")
            st.markdown(api_response)
            api_response = re.sub(r'([\*_~`]{1,2})(.*?)\1', r'\2', api_response )  # Remove markdown formatting for audio transcription
            audio_buffer = audio_transcription(api_response)
            st.audio(audio_buffer, format='audio/mp3')