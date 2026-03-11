import streamlit as st
from PIL import Image
from models.inspector import analyze_vehicle, get_chat_response

st.set_page_config(
    page_title="AI Vehicle Inspector",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 AI Vehicle Inspection Assistant")
st.markdown("Upload a vehicle image to detect damage, get repair recommendations, and ask follow-up questions.")

# Initialize session state for file tracking and chat
if "current_file" not in st.session_state:
    st.session_state.current_file = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "inspection_result" not in st.session_state:
    st.session_state.inspection_result = None

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader(
        "Upload Vehicle Image",
        type=["jpg", "jpeg", "png", "webp"]
    )
    
    if uploaded_file:
        # Reset states if a new file is uploaded
        if st.session_state.current_file != uploaded_file.name:
            st.session_state.current_file = uploaded_file.name
            st.session_state.messages = []
            st.session_state.inspection_result = None
            
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Vehicle", use_container_width=True)

with col2:
    if uploaded_file:
        tab1, tab2 = st.tabs(["📋 Inspection Report", "💬 Chat Assistant"])
        
        with tab1:
            if st.session_state.inspection_result is None:
                with st.spinner("🔍 Analyzing vehicle..."):
                    st.session_state.inspection_result = analyze_vehicle(image)
                    
            st.success("✅ Inspection Complete!")
            st.markdown("### 📋 Inspection Report")
            st.markdown(st.session_state.inspection_result)
            
            # Download report
            st.download_button(
                label="📥 Download Report",
                data=st.session_state.inspection_result,
                file_name="vehicle_inspection_report.txt",
                mime="text/plain"
            )
            
        with tab2:
            st.markdown("### Chat with AI about this vehicle")
            
            # Display chat messages from history on app rerun
            # Use container for chat messages so the input sticks to bottom of tab
            chat_container = st.container(height=400)
            with chat_container:
                for message in st.session_state.messages:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])
            
            # React to user input
            if prompt := st.chat_input("Ask a question about the vehicle..."):
                # Add user message to chat history
                st.session_state.messages.append({"role": "user", "content": prompt})
                
                with chat_container:
                    # Display user message in chat message container
                    with st.chat_message("user"):
                        st.markdown(prompt)
                    
                    # Display assistant response in chat message container
                    with st.chat_message("assistant"):
                        with st.spinner("Thinking..."):
                            response = get_chat_response(image, st.session_state.messages)
                            st.markdown(response)
                            
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})