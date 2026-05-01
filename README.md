# Enterprise AI Interface (Powered by AWS Bedrock)

This is an industrial-grade, end-to-end conversational AI application built with Streamlit and AWS Bedrock. It provides a secure, highly-polished user interface to interact with state-of-the-art foundation models like Meta's LLaMA 3, Anthropic's Claude 3, and Amazon Titan.

## Features

- **Multi-Model Support**: Seamlessly switch between LLaMA 3, Claude 3, and Amazon Titan models.
- **Enterprise Security**: Integrates directly with AWS IAM roles or environment variables for secure credential management.
- **Premium UI/UX**: Features a custom dark-mode glassmorphism design with responsive elements and smooth animations.
- **Session Management**: Full chat history context preservation and dynamic prompt formatting for different model families.
- **Advanced Configuration**: Fine-tune inference parameters like Temperature, Top-P, and Max Tokens on the fly.

## Project Structure

```
amazon_bedrock/
├── app.py                  # Main Streamlit application entry point
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment variables
└── src/
    ├── config.py           # Configuration and model definitions
    ├── bedrock_client.py   # Robust AWS Bedrock abstraction layer
    └── css/
        └── style.css       # Premium custom styling
```

## Setup Instructions

1. **Clone the repository and navigate to the directory.**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure AWS Credentials:**
   Copy `.env.example` to `.env` and fill in your AWS credentials. Alternatively, you can input them directly via the app's sidebar.
   ```bash
   cp .env.example .env
   ```

4. **Run the Application:**
   ```bash
   streamlit run app.py
   ```

## Requirements
- Python 3.8+
- Active AWS Account with Bedrock model access enabled in the chosen region.
