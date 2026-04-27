

from rules import is_valid_choice

EMOJIS = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}

def display_welcome():
    print("=" * 40)
    print("   ROCK  ✊  PAPER  ✋  SCISSORS  ✌️  ")
    print("=" * 40)
    print("  Welcome! Let's play!")
    print("  Type 'quit' anytime to exit.\n")

def display_goodbye():
    print("\n" + "=" * 40)
    print("   Thanks for playing! Goodbye! 👋")
    print("=" * 40)

def display_round_header(round_num):
    print(f"\n{'─' * 40}")
    print(f"  Round {round_num}")
    print(f"{'─' * 40}")

def get_player_choice():
    """Ask the player for their choice. Returns None if they quit."""
    while True:
        print("\n  Options: rock | paper | scissors | quit")
        choice = input("  Your choice: ").strip().lower()

        if choice == "quit":
            return None
        elif is_valid_choice(choice):
            return choice
        else:
            print("  ❌ Invalid choice! Please try again.")

def display_result(result, computer_choice):
    emoji = EMOJIS.get(computer_choice, "")
    if result == "player":
        print(f"\n  🎉 You WIN this round!")
    elif result == "computer":
        print(f"\n  💻 Computer wins this round! {emoji}")
    else:
        print(f"\n  🤝 It's a DRAW!")

def display_score(player, computer):
    print(f"\n  📊 Score -> You: {player.wins} | Computer: {computer.wins} | Draws: {player.draws}")

def ask_play_again():
    """Ask if the player wants to play another round."""
    while True:
        again = input("\n  Play again? (yes / no): ").strip().lower()
        if again in ("yes", "y"):
            return True
        elif again in ("no", "n"):
            return False
        else:
            print("  Please type 'yes' or 'no'.")
