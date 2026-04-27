

import random

CHOICES = ["rock", "paper", "scissors"]

class Player:
    def __init__(self, name):
        self.name = name
        self.wins = 0
        self.losses = 0
        self.draws = 0

    def add_win(self):
        self.wins += 1

    def add_loss(self):
        self.losses += 1

    def add_draw(self):
        self.draws += 1

    def get_stats(self):
        return f"{self.name} -> Wins: {self.wins} | Losses: {self.losses} | Draws: {self.draws}"


class Computer(Player):
    def __init__(self, name):
        super().__init__(name)

    def make_choice(self):
        return random.choice(CHOICES)
