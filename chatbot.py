# Basic Rule-Based Chatbot

def chatbot():

    print("================================")
    print("       SIMPLE PYTHON CHATBOT")
    print("================================")
    print("Type 'bye' to exit the chatbot.")

    while True:

        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thank you!")

        elif user == "what is your name":
            print("Bot: I am a Python chatbot.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user == "thank you" or user == "thanks":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")


# Start chatbot
chatbot()