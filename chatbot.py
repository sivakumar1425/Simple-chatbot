"""A simple, rule-based conversational chatbot."""
def get_response(message, name):
    """Return a predefined response to a normalized message."""
    text = message.strip().lower().rstrip("?!.,")
    if not text:
        return "Please type a message."
    elif text in ("hi", "hello", "hey"):
        return f"Hello {name}! How are you?"
    elif text in ("what is your name", "who are you"):
        return "I am your Python Chatbot."
    elif text in ("how are you",):
        return "I'm doing well. Thanks for asking!"
    elif text in ("thank you", "thanks"):
        return "You're welcome!"
    elif text in ("help",):
        return "Try hi, how are you, what is your name, thanks, or exit."
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand. Type help for supported messages."


def main():
    print("Welcome to AI Chatbot!")
    name = input("Please enter your name: ").strip() or "Sivakumar"
    print(f"Chatbot: Hello {name}! How can I help you?")
    while True:
        message = input("You: ")
        print("Chatbot:", get_response(message, name))
        if message.strip().lower().rstrip("?!.,") in ("exit", "quit", "bye", "goodbye"):
            break


if __name__ == "__main__":
    main()
