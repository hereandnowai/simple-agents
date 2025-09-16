from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

@tool
def calculator(expression: str) -> str:
    """Calculate math expressions like '2+2' or '10*5'"""
    try:
        return str(eval(expression))
    except:
        return "Error"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

# Create a simple prompt template for compatibility
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful math assistant. When a user asks a math question, solve it step by step."),
    ("human", "{input}")
])

# Create a simple executor function that mimics the original behavior
class SimpleExecutor:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
    
    def invoke(self, inputs):
        user_input = inputs["input"]
        try:
            # Try to extract and calculate mathematical expressions
            import re
            
            # Look for mathematical expressions
            math_patterns = [
                r'(\d+[\+\-\*/\^\(\)]+[\d\+\-\*/\^\(\)\s]+)',
                r'what is (.+)\?',
                r'calculate (.+)',
                r'solve[:\s]+(.+)',
            ]
            
            for pattern in math_patterns:
                match = re.search(pattern, user_input.lower())
                if match:
                    expression = match.group(1).strip()
                    expression = expression.replace('^', '**')
                    result = calculator.invoke({'expression': expression})
                    return {"output": f"The answer is: {result}"}
            
            # Fallback to LLM response
            response = self.llm.invoke(f"Please help with this math question: {user_input}")
            return {"output": response.content}
            
        except Exception as e:
            return {"output": f"Error: {str(e)}"}

executor = SimpleExecutor(llm, [calculator])

if __name__ == "__main__":
    # Simple chatbot loop
    print("🤖 AI Agent Chatbot (type 'quit' to exit)")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break
        if not user_input:
            continue
        try:
            result = executor.invoke({"input": user_input})
            print(f"🤖 Agent: {result['output']}")
        except Exception as e:
            print(f"❌ Error: {e}")