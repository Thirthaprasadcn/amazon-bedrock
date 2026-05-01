import os
from dotenv import load_dotenv

load_dotenv()

# Bedrock Models Supported
MODELS = {
    "Meta LLaMA 3 8B Instruct": "meta.llama3-8b-instruct-v1:0",
    "Meta LLaMA 3 70B Instruct": "meta.llama3-70b-instruct-v1:0",
    "Anthropic Claude 3 Haiku": "anthropic.claude-3-haiku-20240307-v1:0",
    "Anthropic Claude 3 Sonnet": "anthropic.claude-3-sonnet-20240229-v1:0",
    "Amazon Titan Text Premier": "amazon.titan-text-premier-v1:0"
}

DEFAULT_MODEL = "Meta LLaMA 3 8B Instruct"
DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
