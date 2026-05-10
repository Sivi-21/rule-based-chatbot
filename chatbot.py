while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am doing great!")

    elif user == "what is your name":
        print("Bot: I am a rule-based chatbot.")

    elif user == "bye" or user == "exit" or user == "quit":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")