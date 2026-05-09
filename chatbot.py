from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("AI Chatbot Started!")
print("Type 'exit' to quit.\n")

conversation = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Add user message
    conversation.append({
        "role": "user",
        "content": user_input
    })

    # Send to OpenAI
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=conversation
    )

    bot_reply = response.choices[0].message.content

    # Print response
    print(f"Bot: {bot_reply}\n")

    # Save assistant response
    conversation.append({
        "role": "assistant",
        "content": bot_reply
    })