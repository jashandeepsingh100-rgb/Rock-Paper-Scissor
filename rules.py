
BEATS = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock"
}

def get_winner(player_choice, computer_choice):
    """
    Returns 'player', 'computer', or 'draw'
    based on the choices made.
    """
    if player_choice == computer_choice:
        return "draw"
    elif BEATS[player_choice] == computer_choice:
        return "player"
    else:
        return "computer"

def is_valid_choice(choice):
    """Check if a choice is valid."""
    return choice in BEATS.keys()
