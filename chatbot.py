from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatOpenAI(
    model="grok-3",
    api_key=os.environ["XAI_API_KEY"],
    base_url="https://api.x.ai/v1",
    temperature=0.7,
)

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chatbot. Goodbye!")
        break

    response = model.invoke(user_input)
    print(f"AI: {response.content}")


