# -------------------------------------------------------------
# Task 4: Simple Rule-Based Chatbot
# Developer: Intern (B.Tech 2nd Year)
# Date: 15/12/2025
# Description: A console chatbot that uses if-elif logic to 
#              reply to basic user inputs.
# -------------------------------------------------------------

import time

def get_bot_reply(user_message):
    """
    This function takes the user's message, processes it,
    and returns the appropriate response based on keywords.
    """
    
    # Cleaning the input (removing spaces and making it lowercase)
    # This is important so 'Hello' and 'hello ' are treated the same.
    cleaned_message = user_message.strip().lower()

    # Logic Block 1: Greetings
    if cleaned_message == "hello" or cleaned_message == "hi":
        return "Hi there! How can I help you today?"
    
    # Logic Block 2: Checking status
    elif "how are you" in cleaned_message:
        return "I'm just a code script, but I'm running bug-free! How are you?"

    # Logic Block 3: Identity
    elif "who are you" in cleaned_message or "name" in cleaned_message:
        return "I am a Python Chatbot built for Task 4."

    # Logic Block 4: Closing the chat
    elif cleaned_message == "bye" or cleaned_message == "exit":
        return "Bye! See you later."

    # Fallback for unknown inputs
    else:
        return "Sorry, I don't know how to answer that yet."

def run_chat_app():
    # Welcome Screen
    print("****************************************")
    print("      WELCOME TO MY CHATBOT APP         ")
    print("      (Type 'bye' to stop chatting)     ")
    print("****************************************")

    # Main Game Loop
    active = True
    while active:
        # 1. Take input
        user_input = input("\nYou: ")
        
        # 2. Check for exit condition immediately
        if user_input.strip().lower() == "bye":
            print("Bot: Goodbye! Have a nice day.")
            active = False
            break
        
        # 3. Get response from our function
        # Adding a small delay to make it feel like the bot is 'thinking'
        # (My mentor suggested this makes UX better!)
        time.sleep(0.5) 
        
        bot_response = get_bot_reply(user_input)
        
        # 4. Print response
        print(f"Bot: {bot_response}")

# Entry point of the script
if __name__ == "__main__":
    run_chat_app()