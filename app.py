import streamlit as st
import os
from src.config import MODELS, DEFAULT_REGION
from src.bedrock_client import BedrockManager

# Must be first
st.set_page_config(
    page_title="Enterprise AI Interface",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "src", "css", "style.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "bedrock_manager" not in st.session_state:
    st.session_state.bedrock_manager = None

# Sidebar Configuration
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    
    # AWS Credentials setup
    st.markdown("### AWS Credentials")
    st.caption("Leave blank to use environment variables (~/.aws/credentials or .env)")
    
    aws_access_key = st.text_input("Access Key ID", type="password")
    aws_secret_key = st.text_input("Secret Access Key", type="password")
    
    region_options = ["us-east-1", "us-west-2", "eu-central-1", "ap-northeast-1"]
    default_index = region_options.index(DEFAULT_REGION) if DEFAULT_REGION in region_options else 0
    region = st.selectbox("Region", region_options, index=default_index)
    
    if st.button("🔌 Connect to Bedrock", use_container_width=True):
        with st.spinner("Establishing secure connection..."):
            manager = BedrockManager(
                access_key=aws_access_key if aws_access_key else os.getenv("AWS_ACCESS_KEY_ID"),
                secret_key=aws_secret_key if aws_secret_key else os.getenv("AWS_SECRET_ACCESS_KEY"),
                region=region
            )
            if manager.connected:
                st.session_state.bedrock_manager = manager
                st.success("✅ Connected successfully!")
            else:
                st.error(f"❌ Connection failed: {manager.error}")
    
    st.divider()
    
    # Model parameters
    st.markdown("### Model Settings")
    selected_model_name = st.selectbox("LLM Engine", list(MODELS.keys()))
    selected_model_id = MODELS[selected_model_name]
    
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1, help="Higher values make output more random")
    top_p = st.slider("Top P", 0.0, 1.0, 0.9, 0.05, help="Nucleus sampling threshold")
    max_tokens = st.slider("Max Tokens", 128, 4096, 1024, 128, help="Maximum length of the generated text")
    
    st.divider()
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Main Chat Interface
st.markdown("<h1>⚡ Enterprise AI Interface</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #475569; font-size: 1.1rem; margin-bottom: 2rem;'>Advanced multimodal conversational engine powered by AWS Bedrock.</p>", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if st.session_state.bedrock_manager and st.session_state.bedrock_manager.connected:
    if prompt := st.chat_input("Enter your prompt here..."):
        # Add user message to state and display it
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Generate response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            message_placeholder.markdown("⏳ Processing...")
            
            try:
                # We pass the full message history so the model has context
                response_text = st.session_state.bedrock_manager.invoke_model(
                    model_id=selected_model_id,
                    messages=st.session_state.messages,
                    temperature=temperature,
                    top_p=top_p,
                    max_tokens=max_tokens
                )
                
                # Update placeholder with actual response
                message_placeholder.markdown(response_text)
                
                # Add assistant message to state
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
            except Exception as e:
                message_placeholder.error(f"Failed to generate response: {e}")
else:
    # Beautiful welcome screen when not connected
    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.6); border: 1px solid rgba(0, 0, 0, 0.05); border-radius: 16px; padding: 3rem; text-align: center; backdrop-filter: blur(10px); margin-top: 2rem; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);">
        <h2 style="font-size: 2rem; margin-bottom: 1rem; color: #1e293b;">👋 Welcome to Enterprise AI</h2>
        <p style="color: #475569; font-size: 1.1rem; max-width: 600px; margin: 0 auto;">
            This system provides secure, high-performance access to state-of-the-art foundation models including LLaMA 3, Claude 3, and Amazon Titan via AWS Bedrock.
        </p>
        <div style="margin-top: 2rem; display: flex; justify-content: center; gap: 2rem; color: #64748b;">
            <div>🔒 Enterprise Security</div>
            <div>⚡ Low Latency</div>
            <div>🧠 Multi-Model Support</div>
        </div>
        <p style="color: #0ea5e9; font-weight: 600; margin-top: 2rem;">
            ← Please configure your AWS credentials in the sidebar to begin.
        </p>
    </div>
    """, unsafe_allow_html=True)
