def get_bot_response(user_input):
    user_idnput = user_input.strip().lower()

    if "hello" in user_input or "hi" in user_input:
        return "Heyyyy!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye!"
    return "I don't understand. Try 'hello', 'how are you', or 'bye'."

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    response = get_bot_response(user_input)
    print("Chatbot:", response)

    if response == "Goodbye!":
        break
