def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi!"

    elif "how are you" in user_input:
        return "I am fine."

    elif "your name" in user_input:
        return "I am Harsh's chatbot."

    elif "help" in user_input:
        return "You can try saying hello, ask my name or ask time."

    elif "time" in user_input:
        import datetime
        return "Current time is: " + str(datetime.datetime.now().strftime("%H:%M:%S"))

    elif "bye" in user_input:
        return "Bye!"

    else:
        return "I don't understand."


def chatbot():
    print("Chatbot started (type 'bye' to exit)")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if "bye" in user_input.lower():
            break


chatbot() 