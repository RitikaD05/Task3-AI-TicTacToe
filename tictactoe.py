import math

class TicTacToeAI:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.stats = {"Wins": 0, "Losses": 0, "Draws": 0}

    def print_board(self):
        print("\n")
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print("| " + " | ".join(row) + " |")
        print("\n")

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == " "]

    def check_winner(self, player):
        win_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8], # Cols
            [0, 4, 8], [2, 4, 6]             # Diagonals
        ]
        return any(all(self.board[i] == player for i in combo) for combo in win_combos)

    def is_draw(self):
        return " " not in self.board

    def minimax(self, depth, is_maximizing):
        if self.check_winner("O"):
            return 10 - depth
        if self.check_winner("X"):
            return depth - 10
        if self.is_draw():
            return 0

        if is_maximizing:
            best_score = -math.inf
            for move in self.available_moves():
                self.board[move] = "O"
                score = self.minimax(depth + 1, False)
                self.board[move] = " "
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = math.inf
            for move in self.available_moves():
                self.board[move] = "X"
                score = self.minimax(depth + 1, True)
                self.board[move] = " "
                best_score = min(score, best_score)
            return best_score

    def best_ai_move(self):
        best_score = -math.inf
        move = None
        for idx in self.available_moves():
            self.board[idx] = "O"
            score = self.minimax(0, False)
            self.board[idx] = " "
            if score > best_score:
                best_score = score
                move = idx
        return move

    def play(self):
        while True:
            self.board = [" " for _ in range(9)]
            print("=== AI Tic-Tac-Toe (You: X | AI: O) ===")
            print("Positions: 1-9 (top-left to bottom-right)")

            while True:
                self.print_board()
                try:
                    choice = int(input("Enter position (1-9): ")) - 1
                    if choice not in self.available_moves():
                        print("Invalid move! Try again.")
                        continue
                except ValueError:
                    print("Please enter a number between 1 and 9.")
                    continue

                self.board[choice] = "X"
                if self.check_winner("X"):
                    self.print_board()
                    print("You win!")
                    self.stats["Wins"] += 1
                    break
                if self.is_draw():
                    self.print_board()
                    print("It's a draw!")
                    self.stats["Draws"] += 1
                    break

                ai_move = self.best_ai_move()
                self.board[ai_move] = "O"
                print(f"AI chose position {ai_move + 1}")
                if self.check_winner("O"):
                    self.print_board()
                    print("AI wins!")
                    self.stats["Losses"] += 1
                    break
                if self.is_draw():
                    self.print_board()
                    print("It's a draw!")
                    self.stats["Draws"] += 1
                    break

            print(f"Scoreboard -> Wins: {self.stats['Wins']} | Losses: {self.stats['Losses']} | Draws: {self.stats['Draws']}")
            if input("Play again? (y/n): ").lower() != 'y':
                break

if __name__ == "__main__":
    game = TicTacToeAI()
    game.play()
