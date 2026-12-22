print("Welcome to Haseem AI Chatbot!")

name = input("what is your name? ")

print("Hello", name, "! Lets chat.")

while True:

    message = input("You: ").lower()

    if message == "hello":
        print("Bot: Hello! How are you?")

    elif message == "how are you":
        print("Bot: I am doing great! Thanks for asking.")

    elif message == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif message == "what is your name":
        print("Bot: I am Haseem AI Chatbot.")  

    elif message == "who are you":
        print("Bot: I am Haseem's AI, your personal AI assisstant")     

    elif "bye" in message:
        print("Bot: Goodbye", name, "! Keep learning AI.")
        break

    else:
        print("Bot: Sorry, I dont understand that yet.")    