# chatbot.py
# ------------------------------
# Import library used to call APIs

import requests
 
# Function: get joke from internet API
def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
 
    # Send request to API
    response = requests.get(url)
 
    # Convert API response into Python dictionary
    data = response.json()
 
    # Combine setup + punchline
    return data["setup"] + " - " + data["punchline"]
 
 
# Function: chatbot replies
def chatbot_response(user_input):
 
    user_input = user_input.lower()
 
    # Basic responses
    if user_input == "help":
        return """
I can:
1. Tell a joke (type: joke)
2. Explain chatbots (type: chatbot)
3. Exit (type: exit)
"""
 
    elif user_input == "chatbot":
        return "A chatbot is a program that talks with users using text or voice."
 
    elif user_input == "joke":
        return get_joke()   # API CALL HERE
 
    elif user_input == "hi":
        return "Hello! How can I help you?"
    
    elif user_input == "how are you":
        return "I'm doing great! Thanks for asking."
    
    elif user_input == "what is your name?":
        return "I am CodeAlpha Bot."
 
    elif user_input == "bye":
        return "Goodbye! Have a nice day"
 
    else:
        return "I don't understand. Type 'help'."
 
 
# ------------------------------
# Startup Menu
print("🤖 Welcome to Smart Chatbot")
print("Type 'help' to see options\n")
 
# Chat loop
while True:
    user = input("You: ")
 
    if user.lower() == "exit":
        print("Bot: Goodbye 👋")
        break
 
    reply = chatbot_response(user)
    print("Bot:", reply)
 