import tkinter as tk
from tictactoe import TicTacToe

class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TicTacToe")

    def run_game(self):
        self.root.mainloop()



g = Game()
g.run_game()