# ============================================================
#   Simple Rule-Based Chatbot
#   Concepts Used: if-elif, functions, loops, input/output
# ============================================================

def get_response(user_input):
    """
    Returns a predefined reply based on the user's input.
    Uses if-elif ladder to match keywords/phrases.
    """
    # Normalize input: lowercase and strip extra spaces
    user_input = user_input.lower().strip()

    # --- Greetings ---
    if user_input in ["hello", "hi", "hey", "howdy"]:
        return "Hi there! How can I help you today?"

    # --- How are you ---
    elif user_input in ["how are you", "how are you?", "how do you do", "how's it going"]:
        return "I'm doing great, thanks for asking!"

    # --- What is your name ---
    elif user_input in ["what is your name", "what's your name", "who are you"]:
        return "I'm ChatBot, your simple rule-based assistant!"

    # --- What can you do ---
    elif user_input in ["what can you do", "help", "what do you do"]:
        return ("I can respond to basic messages like:\n"
                "  - hello / hi / hey\n"
                "  - how are you\n"
                "  - what is your name\n"
                "  - tell me a joke\n"
                "  - bye / goodbye\n"
                "Give one a try!")

    # --- Joke ---
    elif user_input in ["tell me a joke", "joke", "say something funny"]:
        return ("Why don't scientists trust atoms?\n"
                "Because they make up everything!")

    # --- Thank you ---
    elif user_input in ["thank you", "thanks", "thank you!", "thanks!"]:
        return "You're welcome! Happy to help."

    # --- Good morning / afternoon / night ---
    elif user_input in ["good morning"]:
        return "Good morning! Hope you have a wonderful day!"

    elif user_input in ["good afternoon"]:
        return "Good afternoon! Hope your day is going well!"

    elif user_input in ["good night"]:
        return "Good night! Sweet dreams!"

    # --- Goodbye ---
    elif user_input in ["bye", "goodbye", "see you", "see you later", "exit", "quit"]:
        return "EXIT"   # Special signal to stop the loop

    # --- Unknown input ---
    else:
        return ("Sorry, I didn't understand that.\n"
                "Type 'help' to see what I can respond to.")


def run_chatbot():
    """
    Main loop: reads user input, gets a response, prints it.
    Exits when the user says 'bye' or 'goodbye'.
    """
    print("=" * 50)
    print("       Welcome to ChatBot!")
    print("  Type 'bye' or 'goodbye' to exit.")
    print("=" * 50)
    print()

    # ----- Main conversation loop -----
    while True:
        # Get input from the user
        user_input = input("You: ")

        # Skip empty input
        if not user_input.strip():
            print("ChatBot: Please type something!\n")
            continue

        # Get response from the rule engine
        response = get_response(user_input)

        # Check for exit signal
        if response == "EXIT":
            print("ChatBot: Goodbye! Have a great day!\n")
            break

        # Print the bot reply
        print(f"ChatBot: {response}\n")


# ---- Entry point ----
if __name__ == "__main__":
    run_chatbot()
