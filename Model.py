class Model:
    DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)]
    def __init__(self, size=8):
        self.size = size
        self.board = [[' ' for _ in range(self.size)] for _ in range(self.size)]
        self.board[3][3] = "W"
        self.board[4][4] = "W"
        self.board[3][4] = "B"
        self.board[4][3] = "B"
        self.current_player = 'W'
        self.move_history = []


    def get_legal_moves(self, player) -> list[tuple[int, int]]:
        valid = []
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] != ' ':
                    continue
                for dr, dc in self.DIRECTIONS:
                    if self._get_flips_in_direction(r, c, dr, dc, player):
                        valid.append((r, c))
                        break

        return valid

    def _get_flips_in_direction(self, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc

        while self._in_bounds(curr_r, curr_c):
            curr = self.board[curr_r][curr_c]
            if curr == ' ':
                break
            elif curr == player:
                return flips

            flips.append((curr_r, curr_c))
            curr_r, curr_c = curr_r + dr, curr_c + dc
        return []

    def _in_bounds(self, curr_r, curr_c):
        return curr_r >= 0 and curr_r <= self.size-1 and curr_c >= 0 and curr_c <= self.size-1


    def make_move(self, row: int, col: int) -> None:
        self.board[row][col] = self.current_player
        flips = []
        for dr, dc in self.DIRECTIONS:
            flips.extend(self._get_flips_in_direction(row, col, dr, dc, self.current_player))

        self.move_history.append((row, col, flips, self.current_player))

        for r, c in flips:
            self.board[r][c] = self.current_player
        self.current_player = 'B' if self.current_player == 'W' else 'W'

    def skip(self) -> None:
        self.move_history.append((-1, -1, [], self.current_player))
        self.current_player = 'B' if self.current_player == 'W' else 'W'    


    def undo_move(self, row: int, col: int) -> None:
        if row != -1 and self.board[row][col] == ' ':
            raise ValueError(f"Illegal undo at ({row}, {col})")
        if row != -1:
            self.board[row][col] = ' '

        previous_move = self.move_history.pop()
        flipped = previous_move[2]
        other = 'W' if previous_move[3] == 'B' else 'B'
        for r, c in flipped:
            self.board[r][c] = other

        self.current_player = 'B' if self.current_player == 'W' else 'W'


    def check_winner(self) -> str | None:
        if not self.is_terminal():
            return None
        count = 0
        for row in self.board:
            for s in row:
                if s == 'W':
                    count+= 1
                else:
                    count-=1
        if count == 0:
            return 'Draw'
        return 'W' if count > 0 else 'B'

    def is_terminal(self):
        return (
            not self.get_legal_moves('W')
            and not self.get_legal_moves('B')
        )