import os
import google.generativeai as genai
from dotenv import load_dotenv

# This loads the .env file
load_dotenv()

# We are configuring the Gemini client with the api key. In other words, connecting the gemini client with my api key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


# Now we intialize the model
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="You are a helpful assistant."
)

# Start a chat session. It seems like gemeini manages the chat history
chat = model.start_chat(history=[])

print("Chatbot ready! Type 'quit' to exit.\n")

# This is the while loop that controls the lifespan of the chatbot
while True:
    user_input = input("You: ").strip()
    
    # We check if the user typed "quit". If they do, we end the chatbot
    if user_input.lower() == "quit":
        print("Goodbye")
        break

    # If the user did not type anything, the chatbot doesn't do anything either
    if not user_input:
        continue
    
    # This is what the chatbot returns in response to the user input.
    response = chat.send_message(user_input)

    # I am guessing "response" is a json.
    print(f"\nAssistant: {response.text}\n")