
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Connect to Ollama
llm = ChatOllama(
    model="qwen2.5:0.5b",
    temperature=0
)

# System prompt
system_prompt = SystemMessage(
    content="""
    You are a friendly AI assistant.
    Explain technical topics in simple English.
    Keep your answers short and clear.
    Give examples whenever necessary.
    """
)

# Store conversation history
chat_history = [system_prompt]

print("Welcome to My AI Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    chat_history.append(HumanMessage(content=user_input))

    response = llm.invoke(chat_history)

    chat_history.append(AIMessage(content=response.content))

    print("\nAI:", response.content)
