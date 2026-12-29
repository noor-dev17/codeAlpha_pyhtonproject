# Basic Chatbot

def chatbot():

    print("Welcome to Python Chatbot!")
    print("Type 'bye' to exit.")

    while True:

        user = input("\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()