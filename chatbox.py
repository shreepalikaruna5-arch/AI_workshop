import random

responses = {
    "hello": ["Hi!", "Hello!", "Hey!"],
    "how are you": ["I'm good!", "Doing great!", "Awesome!"],
    "can you help me": ["Sure!", "Of course!", "Go ahead!"],
    "what is ai": [
        "AI stands for Artificial Intelligence. It is the ability of machines to perform tasks that normally require human intelligence."
    ],
    "define ai": [
        "Artificial Intelligence is a field of computer science that enables machines to perform tasks that normally require human intelligence."
    ],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care!"]
}

while True:
    user = input("You: ").lower().strip()

    if user == "bye":
        print("Bot:", random.choice(responses["bye"]))
        break

    found = False

    for key in responses:
        if key in user:
            print("Bot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("Bot: I don't understand that yet.")