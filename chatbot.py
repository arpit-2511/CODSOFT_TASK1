
from datetime import datetime

print("=" * 40)
print("       WELCOME TO AI CHATBOT")
print("=" * 40)

name = ""

hour = datetime.now().hour

if hour < 12:
    greeting = "Good Morning!"
elif hour < 17:
    greeting = "Good Afternoon!"
else:
    greeting = "Good Evening!"

print("Bot:", greeting)
print("Bot: Hello! I am your Python chatbot.")
print("Bot: What is your name?")

while True:

    user = input("\nYou: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to talk to you.")

    elif "my name is" in user:
        name = user.replace("my name is", "").strip().title()
        print("Bot: Nice to meet you,", name)

    elif "your name" in user:
        print("Bot: I am a Python Rule-Based Chatbot.")

    elif "how are you" in user:
        print("Bot: I am doing great! How about you?")

    elif "time" in user:
        print("Bot: Current time is", datetime.now().strftime("%I:%M %p"))

    elif "date" in user:
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif "who are you" in user:
        print("Bot: I am a chatbot created using Python.")

    elif "what can you do" in user:
        print("Bot: I can greet you, remember your name,")
        print("     tell you the time and date, and answer questions.")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif "bye" in user or "exit" in user:
        if name:
            print("Bot: Goodbye", name, "! Have a great day.")
        else:
            print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Please try asking something else.")