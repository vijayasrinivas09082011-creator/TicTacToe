import tkinter as tk


class Game:
    """UI layout only for a Tic-Tac-Toe window (no gameplay mechanics)."""

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.resizable(False, False)
        self.root.configure(bg="beige")

        # Main title at the top
        self.title_label = tk.Label(
            self.root,
            text="Tic-Tac-Toe",
            font=("Arial", 24, "bold"),
            bg="beige",
            fg="#333333",
            pady=10,
        )
        self.title_label.grid(row=0, column=0, columnspan=3)

        # Status label below the title
        self.status_label = tk.Label(
            self.root,
            text="Player X's Turn",
            font=("Arial", 14, "bold"),
            bg="beige",
            fg="#444444",
            pady=6,
        )
        self.status_label.grid(row=1, column=0, columnspan=3)

        # Frame holding the 3x3 grid of square boxes
        # Dark background inside the frame creates crisp, clear borders between cells
        board_frame = tk.Frame(self.root, bg="#333333", padx=3, pady=3)
        board_frame.grid(row=2, column=0, columnspan=3, padx=20, pady=10)

        self.buttons = []
        cell_size = 110  # Exact pixel width and height to keep each box a square

        for i in range(9):
            row = i // 3
            col = i % 3

            # A fixed-size Frame forces the Button inside it to be an exact square
            cell_frame = tk.Frame(
                board_frame,
                width=cell_size,
                height=cell_size,
                bg="#333333",
            )
            cell_frame.grid(row=row, column=col, padx=2, pady=2)
            cell_frame.pack_propagate(False)

            btn = tk.Button(
                cell_frame,
                text="",
                font=("Arial", 32, "bold"),
                bg="#f5f5dc",
                activebackground="#e8e8cc",
                relief="solid",
                bd=2,
                # command=...  <-- hook up your move handler here later
            )
            btn.pack(fill="both", expand=True)
            self.buttons.append(btn)

        # Restart button at the bottom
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
            # command=...  <-- hook up your reset handler here later
        )
        self.restart_btn.grid(row=3, column=0, columnspan=3, pady=(6, 16))


if __name__ == "__main__":
    root = tk.Tk()
    app = Game(root)
    root.mainloop()