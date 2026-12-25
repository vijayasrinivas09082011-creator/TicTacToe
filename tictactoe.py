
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
            "x":1,
            "o": -1,
            1:"x",
            -1: "o"
        }

    def check_game_over(self):
        if self.check_winner() != None:
            return True
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return False
        return True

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

    def reset_game(self):
        self.board = [ 
            [0 for _ in range(3)] for _ in range(3)
        ]
        self.row_sums = [0 for _ in range(3)]
        self.col_sums = [0 for _ in range(3)]
        self.diag_sums = 0
        self.oppo_diag_sums = 0
        self.player_turn = 1 

