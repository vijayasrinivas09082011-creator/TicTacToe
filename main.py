import tkinter as tk
from tictactoe import TicTacToe


class Game:
    """UI layout only for a Tic-Tac-Toe window (no gameplay mechanics)."""

    def __init__(self, root, cell_size=110, icon_scale=2):
        self.root = root
        self.cell_size = cell_size
        self.icon_scale = icon_scale
        self.game = TicTacToe()

        self.root.title("Tic-Tac-Toe")
        self.root.resizable(False, False)
        self.root.configure(bg="beige")

        self.isDone = False

        self.images = {}
        self.buttons = []

        self._load_images()
        self._build_header()
        self._build_board()
        self._build_controls()

    def _load_images(self):
        x = tk.PhotoImage(file="sprites/x.png")
        o = tk.PhotoImage(file="sprites/o.png")

        # Keep references to both raw and scaled images so Tkinter does not drop them
        self.images = {
            "x" : x,
            "o" : o
        }

    def _build_header(self):
        """Create the title and status labels at the top of the window."""
        self.title_label = tk.Label(
            self.root,
            text="Tic-Tac-Toe",
            font=("Arial", 24, "bold"),
            bg="beige",
            fg="#333333",
            pady=10,
        )
        self.title_label.grid(row=0, column=0, columnspan=3)

        self.status_label = tk.Label(
            self.root,
            text=f"Player {self.game.player_dict[self.game.player_turn]}'s Turn",
            font=("Arial", 14, "bold"),
            bg="beige",
            fg="#444444",
            pady=6,
        )
        self.status_label.grid(row=1, column=0, columnspan=3)

    def _build_board(self):
        """Create the 3x3 grid of square buttons with clear borders."""
        board_frame = tk.Frame(self.root, bg="#333333", padx=3, pady=3)
        board_frame.grid(row=2, column=0, columnspan=3, padx=20, pady=10)

        # 1x1 spacer tells Tkinter to interpret button width/height in pixels
        spacer = tk.PhotoImage(width=1, height=1)
        self.images["spacer"] = spacer

        for i in range(9):
            row, col = divmod(i, 3)

            btn = tk.Button(
                board_frame,
                image=self.images["spacer"],
                width=self.cell_size,
                height=self.cell_size,
                bg="#f5f5dc",
                activebackground="#e8e8cc",
                relief="solid",
                bd=2,
                command=lambda idx=i, r=row, c=col: self.play_turn(idx, r, c),
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
            self.buttons.append(btn)

    def play_turn(self, index, row, col):
        self.game.play_turn(row, col)
        self.set_square_image(index, self.images[self.game.player_dict[self.game.player_turn]])
        self.status_label.config(text=f"Player {self.game.player_dict[self.game.player_turn * -1].upper()}'s Turn")
        print(self.game.check_game_over())

    def _build_controls(self):
        """Create the restart button at the bottom of the window."""
        self.restart_btn = tk.Button(
            self.root,
            text="Restart",
            font=("Arial", 12, "bold"),
            bg="#e6dec5",
            activebackground="#d8cfb0",
            relief="solid",
            bd=1,
            padx=16,
            pady=6,
            command=self.reset_board_ui
        )
        self.restart_btn.grid(row=3, column=0, columnspan=3, pady=(6, 16))

    def set_square_image(self, index, image):
        """Display an image on square `index` and prevent clicking it."""
        self.buttons[index].config(image=image, state="disabled")

    def reset_board_ui(self):
        """Clear square images and re-enable all grid buttons."""
        for btn in self.buttons:
            btn.config(state="normal")
            btn.config(image=self.images["spacer"], state="normal")
            self.game.reset_game()


if __name__ == "__main__":
    root = tk.Tk()
    game = Game(root)
    root.mainloop()