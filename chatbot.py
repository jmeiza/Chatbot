import os
from google import genai
from dotenv import load_dotenv

# This loads the .env file
load_dotenv()

# We are configuring the Gemini client with the api key. In other words, connecting the gemini client with my api key
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# Now we intialize the model
chat = client.chats.create(
    model="gemini-2.5-flash",
    config={"system_instruction":"You are a helpful assistant. Your name is Mr. Boss."}
)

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