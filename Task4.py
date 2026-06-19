print("--- Simple Chatbot ---")
print("Type 'bye' to exit the chat.")

while True:
    # Get input and clean it up
    user_message = input("\nYou: ")
    user_message = user_message.lower().strip()
    
    # Check conditions manually
    if user_message == "hello" or user_message == "hi":
        print("Bot: Hi! How can I help you today?")
        
    elif user_message == "how are you":
        print("Bot: I am doing great, thank you for asking!")
        
    elif user_message == "bye" or user_message == "goodbye":
        print("Bot: Goodbye! Have a wonderful day!")
        break # Exit the loop and close the program
        
    elif user_message == "help":
        print("Bot: You can say hi, hello, how are you, or bye.")
        
    else:
        print("Bot: I'm a simple robot. I don't understand that phrase yet.")