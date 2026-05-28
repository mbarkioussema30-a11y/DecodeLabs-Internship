print("Welcome to the chatbot!")

while True:

    user_input = input("You: ").strip().lower()

    if user_input == "hello":
        print("Bot: Hi!")

    elif user_input == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user_input == "what is your name":
        print("Bot: I am a Python chatbot.")

    elif user_input == "what can you do":
        print("Bot: I can answer simple questions.")

    elif user_input == "thanks":
        print("Bot: You're welcome!")

    elif user_input == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: I don't understand.")