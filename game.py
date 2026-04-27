
from player import Player, Computer
from rules import get_winner
from ui import (
    display_score, display_result, get_player_choice,
    ask_play_again, display_round_header
)

class Game:
    def __init__(self):
        self.player = Player("You")
        self.computer = Computer("Computer")
        self.round = 1

    def play_round(self):
        display_round_header(self.round)

        player_choice = get_player_choice()
        if player_choice is None:
            return False  # Player wants to quit

        computer_choice = self.computer.make_choice()

        print(f"\n  You chose   : {player_choice.upper()}")
        print(f"  Computer chose: {computer_choice.upper()}")

        result = get_winner(player_choice, computer_choice)

        if result == "player":
            self.player.add_win()
            self.computer.add_loss()
        elif result == "computer":
            self.computer.add_win()
            self.player.add_loss()

        display_result(result, computer_choice)
        display_score(self.player, self.computer)

        self.round += 1
        return True

    def run(self):
        while True:
            keep_playing = self.play_round()
            if not keep_playing:
                break
            if not ask_play_again():
                break

        print(f"\n  Final Score -> You: {self.player.wins} | Computer: {self.computer.wins}")
