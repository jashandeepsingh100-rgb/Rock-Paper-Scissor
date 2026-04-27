
from game import Game
from ui import display_welcome, display_goodbye

def main():
    display_welcome()

    game = Game()
    game.run()

    display_goodbye()

if __name__ == "__main__":
    main()
