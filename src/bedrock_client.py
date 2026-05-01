import boto3
import json
import logging

logger = logging.getLogger(__name__)

class BedrockManager:
    def __init__(self, access_key=None, secret_key=None, region=None):
        self.region = region
        self.connected = False
        self.error = None
        
        try:
            if access_key and secret_key:
                self.session = boto3.Session(
                    aws_access_key_id=access_key,
                    aws_secret_access_key=secret_key,
                    region_name=region
                )
            else:
                self.session = boto3.Session(region_name=region)
            
            self.client = self.session.client("bedrock-runtime")
            self.connected = True
        except Exception as e:
            logger.error(f"Failed to initialize Bedrock client: {e}")
            self.error = str(e)

    def format_prompt(self, messages, provider):
        """Format the chat history into a provider-specific prompt format."""
        if provider == "meta":
            # LLaMA 3 Prompt Formatting
            full_prompt = "<|begin_of_text|>"
            for msg in messages:
                role = msg["role"]
                content = msg["content"]
                # Map standard roles to LLaMA 3 specific roles
                if role == "assistant":
                    full_prompt += f"<|start_header_id|>assistant<|end_header_id|>\n\n{content}<|eot_id|>"
                else:
                    full_prompt += f"<|start_header_id|>user<|end_header_id|>\n\n{content}<|eot_id|>"
            full_prompt += "<|start_header_id|>assistant<|end_header_id|>\n\n"
            return full_prompt
        
        elif provider == "amazon":
            # Titan Text Prompt Formatting
            full_prompt = ""
            for msg in messages:
                prefix = "User: " if msg["role"] == "user" else "Bot: "
                full_prompt += f"{prefix}{msg['content']}\n"
            full_prompt += "Bot: "
            return full_prompt
            
        return messages # For models like anthropic that take message arrays natively

    def invoke_model(self, model_id, messages, temperature=0.7, top_p=0.9, max_tokens=512):
        if not self.connected:
            raise Exception("Bedrock client is not connected.")

        # Determine the model provider to structure the payload correctly
        provider = model_id.split('.')[0]
        
        if provider == "meta":
            formatted_prompt = self.format_prompt(messages, provider)
            body = {
                "prompt": formatted_prompt,
                "temperature": temperature,
                "top_p": top_p,
                "max_gen_len": max_tokens
            }
        elif provider == "anthropic":
            # Claude 3 Messages API
            formatted_messages = []
            for msg in messages:
                # Map any role to user/assistant only
                role = "user" if msg["role"] == "user" else "assistant"
                formatted_messages.append({"role": role, "content": msg["content"]})
                
            body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": max_tokens,
                "temperature": temperature,
                "top_p": top_p,
                "messages": formatted_messages
            }
        elif provider == "amazon":
            formatted_prompt = self.format_prompt(messages, provider)
            body = {
                "inputText": formatted_prompt,
                "textGenerationConfig": {
                    "maxTokenCount": max_tokens,
                    "stopSequences": ["User:"],
                    "temperature": temperature,
                    "topP": top_p
                }
            }
        else:
            raise ValueError(f"Unsupported model provider: {provider}")

        try:
            response = self.client.invoke_model(
                modelId=model_id,
                body=json.dumps(body),
                contentType="application/json",
                accept="application/json"
            )
            
            response_body = json.loads(response["body"].read())
            
            if provider == "meta":
                return response_body.get("generation", "")
            elif provider == "anthropic":
                return response_body.get("content", [{"text": ""}])[0].get("text", "")
            elif provider == "amazon":
                return response_body.get("results", [{"outputText": ""}])[0].get("outputText", "")
                
        except Exception as e:
            logger.error(f"Error invoking model {model_id}: {e}")
            raise e
