import gradio as gr
import json
from calculator_agent import executor

# Load branding
with open('branding.json') as f:
    brand = json.load(f)['brand']

def chat_with_agent(message, history):
    """Function to handle chat interactions with the agent"""
    try:
        result = executor.invoke({"input": message})
        return result['output']
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Create Gradio interface
demo = gr.ChatInterface(
    fn=chat_with_agent,
    title=f"🤖 {brand['organizationName']} Calculator Agent",
    description=f"Ask me to perform calculations or solve math problems! | {brand['slogan']}",
    examples=[
        "What is 25 * 47?",
        "Calculate the square root of 144",
        "What's 15% of 200?",
        "Solve: (10 + 5) * 3 - 8",
        "What is 2^10?",
    ],
    chatbot=gr.Chatbot(height=400, type="messages", avatar_images=(None, brand['chatbot']['avatar'])),
    textbox=gr.Textbox(placeholder="Enter your math question here...", container=False, scale=7),
)

if __name__ == "__main__":
    demo.launch(share=True)