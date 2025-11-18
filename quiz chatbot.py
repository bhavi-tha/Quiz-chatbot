print("🧠 Quiz Chatbot: Welcome to the Quiz!")
print("Type 'quit' anytime to stop.\n")

questions = [
    ("What is the capital of India?", "delhi"),
    ("5 + 7 = ?", "12"),
    ("Who invented Python programming language?", "guido van rossum"),
    ("What is the largest ocean in the world?", "pacific"),
    ("Binary of 5 is?", "101")
]

score = 0
total = len(questions)

for question, answer in questions:
    user = input(f"You: {question}\nYour Answer: ").lower()

    if user == "quit":
        print("\n🛑 Quiz Ended by User.")
        break

    if user == answer:
        print("🤖 Chatbot: Correct! 🎉\n")
        score += 1
    else:
        print(f"🤖 Chatbot: Wrong! The correct answer is '{answer}'.\n")

print("===================================")
print(f"🎯 Final Score: {score}/{total}")
print("===================================")

if score == total:
    print("🥳 Excellent! You got all questions correct!")
elif score >= total // 2:
    print("👍 Good job! You did well.")
else:
    print("😊 Keep practicing, you'll improve!")
