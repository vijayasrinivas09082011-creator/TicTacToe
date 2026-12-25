
class TicTacToe:
    def __init__(self):
        self.board = [ 
            [0 for _ in range(3)] for _ in range(3)
        ]
        self.row_sums = [0 for _ in range(3)]
        self.col_sums = [0 for _ in range(3)]
        self.diag_sums = 0
        self.oppo_diag_sums = 0
        self.player_turn = 1 # 1 = player 1(X), -1 = player 2(O)
        self.player_dict = {
            "X":1,
            "O": -1,
            1:"X",
            -1: "O"
        }

    def check_game_over(self):
        for i in range(3):
            if abs(self.row_sums[i]) == 3 or abs(self.col_sums[i] == 3):
                return True
        return abs(self.diag_sums) == 3 or abs(self.oppo_diag_sums == 3)

    def check_winner(self):
        if self.diag_sums == 3 or self.oppo_diag_sums == 3:
            return "X"
        elif self.oppo_diag_sums == -3 or self.diag_sums == -3:
            return "O"
        for i in range(3):
            if self.row_sums[i] == 3 or self.col_sums[i] == 3:
                return "X"
            elif self.row_sums[i] == -3 or self.col_sums[i] == -3:
                return "O"
        return None # means board is full

    def play_turn(self, row, col):
        if 0 > row > 2 or 0 > col > 2:
            return False
        if self.board[row][col] != 0:
            return False
        self.board[row][col] = self.player_dict[self.player_turn]
        self.row_sums[row] += self.player_turn
        self.col_sums[col] += self.player_turn
        if row == col:
            self.diag_sums += self.player_turn
        if row + col == 2:
            self.oppo_diag_sums += self.player_turn
        self.player_turn *= -1 # switches the player
        return True

    def print_board(self):
        for i in range(3):
            for j in range(3):
                print(self.board[i][j], end=" ")
            print()


def main():
    game = TicTacToe()
    while True:
        game.print_board()
        row = int(input("Enter row: "))
        col = int(input("Enter col: "))
        game.play_turn(row, col)
        print("New Turn")

        if game.check_game_over():
            break


if __name__ == "__main__":
    main()