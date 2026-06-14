import random

print("=" * 40)
print("     ROCK - PAPER - SCISSORS GAME")
print("=" * 40)

# Score tracking
user_score = 0
computer_score = 0
ties = 0

choices = ["rock", "paper", "scissors"]

emojis = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}

def get_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock"     and computer == "scissors") or \
         (user == "scissors" and computer == "paper")   or \
         (user == "paper"    and computer == "rock"):
        return "user"
    else:
        return "computer"

while True:
    print("\nChoose your move:")
    print("  1. Rock     🪨")
    print("  2. Paper    📄")
    print("  3. Scissors ✂️")
    print("  4. Quit")

    choice = input("\nEnter your choice (1/2/3/4): ").strip()

    if choice == '4':
        print("\n" + "=" * 40)
        print("        FINAL SCOREBOARD")
        print("=" * 40)
        print(f"  You      : {user_score}")
        print(f"  Computer : {computer_score}")
        print(f"  Ties     : {ties}")
        print("=" * 40)
        print("Thanks for playing! Goodbye 👋")
        break

    if choice not in ['1', '2', '3']:
        print("❌ Invalid choice! Enter 1, 2, 3, or 4.")
        continue

    user_choice     = choices[int(choice) - 1]
    computer_choice = random.choice(choices)

    print("\n" + "-" * 40)
    print(f"  You chose      : {emojis[user_choice]}  {user_choice.capitalize()}")
    print(f"  Computer chose : {emojis[computer_choice]}  {computer_choice.capitalize()}")
    print("-" * 40)

    result = get_winner(user_choice, computer_choice)

    if result == "tie":
        print("  🤝 It's a TIE!")
        ties += 1
    elif result == "user":
        print("  🎉 YOU WIN this round!")
        user_score += 1
    else:
        print("  💻 COMPUTER WINS this round!")
        computer_score += 1

    print(f"\n  Score → You: {user_score}  |  Computer: {computer_score}  |  Ties: {ties}")

    play_again = input("\n  Play another round? (yes/no): ").strip().lower()
    if play_again not in ['yes', 'y']:
        print("\n" + "=" * 40)
        print("        FINAL SCOREBOARD")
        print("=" * 40)
        print(f"  You      : {user_score}")
        print(f"  Computer : {computer_score}")
        print(f"  Ties     : {ties}")
        print("=" * 40)
        print("Thanks for playing! Goodbye 👋")
        break