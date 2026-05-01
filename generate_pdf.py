from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Enterprise AI Interface', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, 'Synopsis & Technical Explanation', 0, 1, 'C')
        self.ln(10)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, body)
        self.ln(6)

pdf = PDF()
pdf.add_page()

synopsis = """
The Enterprise AI Interface is an industrial-grade conversational application designed to provide secure, high-performance access to state-of-the-art foundation models. Powered by AWS Bedrock, it seamlessly bridges end-users with advanced Large Language Models (LLMs) such as Meta's LLaMA 3, Anthropic's Claude 3, and Amazon Titan. 

The project aims to demonstrate a scalable, modular architecture built on Streamlit, featuring a premium glassmorphism-inspired UI, enterprise-grade security for credential management, and dynamic model parameter configurations. It serves as a foundational blueprint for businesses aiming to integrate generative AI capabilities into their workflows without compromising on user experience or data privacy.
"""

architecture = """
The system is divided into three primary components:
1. User Interface (app.py & style.css): Built using Streamlit, the frontend provides a highly responsive and visually appealing chat interface. Custom CSS is injected to override default styles, introducing a modern light theme with Google Fonts ('Outfit').
2. Application Logic (config.py): Manages state and configuration variables, standardizing the model IDs and default settings across the application.
3. Cloud Integration Layer (bedrock_client.py): A robust abstraction layer over the 'boto3' library. It handles AWS authentication, prompt formatting specific to different model families, and the API invocation to AWS Bedrock.
"""

working = """
1. Authentication: The user provides AWS IAM credentials (either via environment variables or the secure sidebar inputs). The BedrockManager class initializes a Boto3 session.
2. Configuration: The user selects their desired LLM engine and adjusts inference parameters (Temperature, Top P, Max Tokens) in real-time.
3. Prompt Processing: When a message is sent, the system preserves the chat history context. The bedrock_client intelligently formats this history into the specific schema expected by the chosen model (e.g., specific tags for LLaMA 3, or the Messages API format for Claude 3).
4. Inference & Response: The formatted payload is sent securely to AWS Bedrock. The generated response is parsed, returned to the Streamlit app, and displayed in the chat interface using markdown rendering.
"""

features = """
- Multi-Model Support: Effortlessly switch between completely different model providers with a single click.
- Session Management: Full chat history context preservation.
- Secure Credentialing: Safe handling of AWS keys using python-dotenv.
- Premium UI/UX: Custom animations, glassmorphism elements, and responsive layout.
"""

pdf.chapter_title('1. Synopsis')
pdf.chapter_body(synopsis.strip())

pdf.chapter_title('2. System Architecture')
pdf.chapter_body(architecture.strip())

pdf.chapter_title('3. Working Mechanism')
pdf.chapter_body(working.strip())

pdf.chapter_title('4. Key Features')
pdf.chapter_body(features.strip())

pdf.output('Synopsis_and_Explanation.pdf')
