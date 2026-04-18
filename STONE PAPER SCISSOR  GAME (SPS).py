import random

choices = ["stone", "paper", "scissor"]

user_score = 0
computer_score = 0

def get_result(user, computer):
    if user == computer:
        return "draw"
    elif (user == "stone" and computer == "scissor") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissor" and computer == "paper"):
        return "win"
    else:
        return "lose"

print(" Welcome to Stone Paper Scissors Game!")

while True:
    user_choice = input("\nEnter stone, paper, or scissor (or 'exit' to quit): ").lower()
    
    if user_choice == "exit":
        print("\n👋 Game Over")
        print(f"Final Score -> You: {user_score} | Computer: {computer_score}")
        break

    if user_choice not in choices:
        print("❌ Invalid choice! Try again.")
        continue

    computer_choice = random.choice(choices)
    print(f"🤖 Computer chose: {computer_choice}")

    result = get_result(user_choice, computer_choice)

    if result == "win":
        print("✅ You win!")
        user_score += 1
    elif result == "lose":
        print("❌ You lose!")
        computer_score += 1
    else:
        print("🤝 It's a draw!")

    print(f"Score -> You: {user_score} | Computer: {computer_score}")