from utils import Block, Screen
from utils import GameOver

import keyboard

class Game:

    def __init__(self):
        self.screen = Screen()
    
    def run(self):
        self.screen.show_screen(add=True)
        keyboard.on_press(self.events)
        keyboard.wait()

    def events(self, event):
        try:
            if hasattr(self.screen, f"press_{event.name}"):
                getattr(self.screen, f"press_{event.name}")()
                self.screen.show_screen(add=True)        
        except GameOver:
            print("Game Over\nYa no hay movimientos")

if __name__ == '__main__':
    game = Game()
    try:
        game.run()
    except GameOver:
        print("Game Over\nYa no hay movimientos")
