import streamlit as st
import requests
from PIL import Image, ImageDraw
import json

# Set API endpoint and credentials
api_endpoint = 'https://api.groq.com/v1/vision'
api_key = 'YOUR_API_KEY'

# Create Streamlit app
st.title('AI Visual Report Generator')

# Upload image
image_file = st.file_uploader('Upload an image', type=['jpg', 'png'])
if image_file is not None:
    # Send image to vision model
    image = Image.open(image_file)
    response = requests.post(api_endpoint, headers={'Authorization': f'Bearer {api_key}'}, files={'image': image_file})
    if response.status_code == 200:
        # Parse JSON response
        json_response = response.json()
        
        # Draw transparent overlays on the image
        draw = ImageDraw.Draw(image)
        for object in json_response['objects']:
            x, y, w, h = object['bbox']
            draw.rectangle((x, y, x+w, y+h), outline='red')
        
        # Display outputs
        st.header('Annotated Image')
        st.image(image)
        st.header('Summary')
        st.write(json_response['summary'])
        st.header('Raw JSON')
        st.json(json_response)
        st.header('Object Table')
        st.table(json_response['objects'])
    else:
        st.error('Failed to retrieve data from vision model')
