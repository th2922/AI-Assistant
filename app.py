import streamlit as st
from PIL import Image
from models.inspector import analyze_vehicle

st.set_page_config(
    page_title="AI Vehicle Inspector",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 AI Vehicle Inspection Assistant")
st.markdown("Upload a vehicle image to detect damage and get repair recommendations.")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader(
        "Upload Vehicle Image",
        type=["jpg", "jpeg", "png", "webp"]
    )
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Vehicle", use_container_width=True)

with col2:
    if uploaded_file:
        with st.spinner("🔍 Analyzing vehicle..."):
            result = analyze_vehicle(image)
        
        st.success("✅ Inspection Complete!")
        st.markdown("### 📋 Inspection Report")
        st.markdown(result)
        
        # Download report
        st.download_button(
            label="📥 Download Report",
            data=result,
            file_name="vehicle_inspection_report.txt",
            mime="text/plain"
        )