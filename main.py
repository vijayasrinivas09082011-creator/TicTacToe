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
        self.set_image(index, self.images[self.game.player_dict[self.game.player_turn]])
        self.status_label.config(text=f"Player {self.game.player_dict[self.game.player_turn * -1].upper()}'s Turn")
        if self.game.check_game_over():
            self.winner_screen()

    def winner_screen(self):
        winner = self.game.check_winner()
        winning_team = f"Player {winner}" if winner is not None else "No one"

        info_screen = tk.Toplevel(self.root)
        info_screen.title("Who won")
        info_screen.transient(self.root)
        info_screen.resizable(False, False)

        label = tk.Label(
            info_screen,
            text=f"{winning_team} won, Restart to Play Again",
            font=("Arial", 14, "bold"),
            padx=24,
            pady=16,
        )
        label.pack()

        close_btn = tk.Button(
            info_screen,
            text="OK",
            command=info_screen.destroy,
            padx=12,
            pady=4,
        )
        close_btn.pack(pady=(0, 14))

        self.root.update_idletasks()
        info_screen.update_idletasks()

        parent_x = self.root.winfo_x()
        parent_y = self.root.winfo_y()
        parent_w = self.root.winfo_width()
        parent_h = self.root.winfo_height()

        popup_w = info_screen.winfo_width()
        popup_h = info_screen.winfo_height()

        x = parent_x + (parent_w - popup_w) // 2
        y = parent_y + (parent_h - popup_h) // 2

        info_screen.geometry(f"+{x}+{y}")
        info_screen.focus()

        

    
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
            command=self.reset_board
        )
        self.restart_btn.grid(row=3, column=0, columnspan=3, pady=(6, 16))

    def set_image(self, index, image):
        self.buttons[index].config(image=image, state="disabled")

    def reset_board(self):
        for btn in self.buttons:
            btn.config(state="normal")
            btn.config(image=self.images["spacer"], state="normal")
            self.game.reset_game()

if __name__ == "__main__":
    root = tk.Tk()
    game = Game(root)
    root.mainloop()